"""Estimate owner and AI time on one project from local Claude Code and Codex session logs.

    python time_spent.py [PROJECT_DIR] [--since YYYY-MM-DD]

Reads timestamps and event kinds only; prints no message text. Both figures are estimates:
- AI time: from each owner message to the agent's last step, ignoring stops longer than --cap minutes.
- Owner time: from the agent's last step to the owner's next message, at most --cap minutes each.
  It misses testing, meetings and thinking done away from the chat.
"""
import argparse, json, os
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path


def norm(path):
    return os.path.normcase(os.path.abspath(path))


def inside(cwd, root):
    c = norm(cwd)
    return c == root or c.startswith(root + os.sep)


def stamp(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone()


def claude_events(line):
    """('owner'|'agent', time) or None, plus cwd."""
    cwd, kind = line.get("cwd"), line.get("type")
    if kind not in ("user", "assistant") or line.get("isSidechain") or line.get("isMeta") or not line.get("timestamp"):
        return cwd, None
    if kind == "assistant":
        return cwd, "agent"
    content = (line.get("message") or {}).get("content")
    if isinstance(content, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
            return cwd, "agent"
        content = " ".join(b.get("text", "") for b in content if isinstance(b, dict))
    # Notifications and injected reminders are not the owner typing.
    return cwd, "agent" if str(content).lstrip().startswith("<") else "owner"


def codex_events(line):
    payload = line.get("payload") or {}
    cwd = payload.get("cwd")
    kind = payload.get("type")
    if not line.get("timestamp"):
        return cwd, None
    if line.get("type") == "event_msg" and kind == "user_message":
        return cwd, "owner"
    if line.get("type") in ("event_msg", "response_item") and kind in ("agent_message", "function_call", "function_call_output", "task_complete"):
        return cwd, "agent"
    return cwd, None


def sessions(folder, pattern, read, root):
    for path in Path(folder).glob(pattern) if Path(folder).is_dir() else []:
        events, mine = [], False
        with path.open(encoding="utf-8", errors="replace") as f:
            for raw in f:
                try:
                    line = json.loads(raw)
                except ValueError:
                    continue
                cwd, who = read(line)
                if cwd and inside(cwd, root):
                    mine = True
                if who:
                    events.append((stamp(line["timestamp"]), who))
        if mine:
            yield sorted(events)


def measure(all_sessions, cap, since):
    weeks = defaultdict(lambda: [timedelta(), timedelta(), 0])
    count = 0
    for events in all_sessions:
        count += 1
        for (a, _), (b, who) in zip(events, events[1:]):
            if since and b.date().isoformat() < since:
                continue
            week = weeks[(b.date() - timedelta(b.weekday())).isoformat()]
            gap = b - a
            if who == "agent" and gap <= cap:
                week[1] += gap
            elif who == "owner":
                week[0] += min(gap, cap)
                week[2] += 1
    return count, weeks


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("project", nargs="?", default=".")
    p.add_argument("--since", default="")
    p.add_argument("--cap", type=int, default=10)
    p.add_argument("--claude-dir", default=str(Path.home() / ".claude" / "projects"))
    p.add_argument("--codex-dir", default=str(Path.home() / ".codex" / "sessions"))
    a = p.parse_args()
    root = norm(a.project)
    found = list(sessions(a.claude_dir, "*/*.jsonl", claude_events, root)) + list(sessions(a.codex_dir, "**/*.jsonl", codex_events, root))
    count, weeks = measure(found, timedelta(minutes=a.cap), a.since)
    if not weeks:
        print("No local sessions found for this project: owner and AI time are unknown from logs.")
    else:
        print(f"Estimated from {count} local sessions on this machine (owner gaps capped at {a.cap} min)")
        print("week of     | owner h | AI h | owner messages")
        for week, (owner, ai, n) in sorted(weeks.items()):
            print(f"{week}  | {owner.total_seconds() / 3600:7.1f} | {ai.total_seconds() / 3600:4.1f} | {n}")
