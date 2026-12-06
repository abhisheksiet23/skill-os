#!/usr/bin/env python3
"""Run a test command with an enforced time limit, a full log and a short summary.

  python run_bounded.py --limit SECONDS --log FILE [--history FILE --label NAME] -- COMMAND [ARG ...]

When the command ends or reaches the limit, processes it started that are still
running are stopped, so do not use this to start a server that must stay up.
No other process is touched. A run stopped at the limit is NOT RUN TO COMPLETION
and exits 124; otherwise the command's own exit code is returned. Exit code 0 does
not show that any test ran: read the summary. Ask the test tool for verbose,
unbuffered output (for example unittest -v with python -u) so that a stopped run
shows which test it had reached.

--history appends the label, duration and outcome as one JSON line, so test times
are recorded without extra work. The command is never written there. The log and
the printed lines hold whatever the command printed: keep secrets out of it and
keep the log out of version control.
"""
import argparse
import ctypes
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

NOT_COMPLETED = 124
PROBLEM = re.compile(r"\b(FAIL|FAILED|ERROR|Traceback|Unhandled)\b|^\s*(✗|✘|not ok)\b")
WIDTH = 300


class WindowsJob:
    """A job object: ending it ends every process started inside it, even after a parent has exited."""

    def __init__(self, process):
        from ctypes import wintypes

        class Basic(ctypes.Structure):
            _fields_ = [("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                        ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                        ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                        ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD),
                        ("SchedulingClass", wintypes.DWORD)]

        class Counters(ctypes.Structure):
            _fields_ = [(f"counter{i}", ctypes.c_uint64) for i in range(6)]

        class Extended(ctypes.Structure):
            _fields_ = [("Basic", Basic), ("Io", Counters), ("ProcessMemoryLimit", ctypes.c_size_t),
                        ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                        ("PeakJobMemoryUsed", ctypes.c_size_t)]

        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.CreateJobObjectW.restype = wintypes.HANDLE
        kernel.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
        kernel.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
        kernel.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
        kernel.TerminateJobObject.argtypes = [wintypes.HANDLE, wintypes.UINT]
        kernel.CloseHandle.argtypes = [wintypes.HANDLE]
        self.kernel = kernel
        self.handle = kernel.CreateJobObjectW(None, None)
        if not self.handle:
            raise ctypes.WinError(ctypes.get_last_error())

        limits = Extended()
        limits.Basic.LimitFlags = 0x2000  # stop the job's processes if this runner itself dies
        extended_limit_information = 9
        if not (kernel.SetInformationJobObject(self.handle, extended_limit_information,
                                               ctypes.byref(limits), ctypes.sizeof(limits))
                and kernel.AssignProcessToJobObject(self.handle, int(process._handle))):
            error = ctypes.WinError(ctypes.get_last_error())
            kernel.CloseHandle(self.handle)
            raise error

    def stop(self):
        self.kernel.TerminateJobObject(self.handle, 1)
        self.kernel.CloseHandle(self.handle)


def start(command, log):
    options = {"stdin": subprocess.DEVNULL, "stdout": log, "stderr": subprocess.STDOUT}
    if os.name != "nt":
        process = subprocess.Popen(command, start_new_session=True, **options)

        def stop():
            # A descendant that starts its own session escapes this group.
            for sent in (signal.SIGTERM, signal.SIGKILL):
                try:
                    os.killpg(process.pid, sent)
                except (ProcessLookupError, PermissionError):
                    return
                time.sleep(1)

        return process, stop

    process = subprocess.Popen(command, **options)
    try:
        # A child started in the instant before this assignment would not be included.
        return process, WindowsJob(process).stop
    except OSError as error:
        print(f"warning: process grouping unavailable ({error}); processes may need checking afterwards")

        def stop():
            if process.poll() is None:
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], capture_output=True)

        return process, stop


def summary(path, passed):
    problems, tail = [], deque(maxlen=5 if passed else 15)
    with path.open(encoding="utf-8", errors="replace") as log:
        for line in log:
            line = line.rstrip()[:WIDTH]
            tail.append(line)
            if not passed and len(problems) < 20 and PROBLEM.search(line):
                problems.append(line)
    if problems:
        print("-- first lines that look like problems")
        print("\n".join(problems))
    print("-- end of log")
    print("\n".join(tail) if tail else "(the command printed nothing)")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--limit", type=float, required=True, help="seconds")
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--history", type=Path)
    parser.add_argument("--label", default="tests")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command or args.limit <= 0:
        parser.error("give a positive --limit and a command after --")
    # Windows only finds launchers such as npm.cmd when the full name is resolved first.
    command = [shutil.which(command[0]) or command[0], *command[1:]]

    args.log.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    code = NOT_COMPLETED
    with args.log.open("wb") as log:
        try:
            process, stop = start(command, log)
        except OSError as error:
            sys.exit(f"could not start the command: {error}")
        try:
            code = process.wait(timeout=args.limit)
            outcome = "PASSED (exit 0)" if code == 0 else f"FAILED (exit {code})"
        except subprocess.TimeoutExpired:
            outcome = f"NOT RUN TO COMPLETION (stopped at {args.limit:g} s)"
        except KeyboardInterrupt:
            outcome = "NOT RUN TO COMPLETION (interrupted)"
        finally:
            stop()
    seconds = round(time.monotonic() - started, 1)

    print(f"{args.label}: {outcome} after {seconds} s. Full log: {args.log}")
    summary(args.log, code == 0)
    if args.history:
        record = {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "label": args.label,
                  "seconds": seconds, "limit": args.limit, "outcome": outcome}
        args.history.parent.mkdir(parents=True, exist_ok=True)
        with args.history.open("a", encoding="utf-8") as history:
            history.write(json.dumps(record) + "\n")
    sys.exit(code if code >= 0 else 1)


if __name__ == "__main__":
    main()
