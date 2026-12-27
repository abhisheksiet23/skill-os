"""List work that exists only on this machine, in every git folder under a project.

    python unsaved.py [PROJECT_DIR]

Read-only. A folder inside a larger repository is counted on its own files and commits.
Counts come from git; "behind" reflects the last fetch, not the server now.
"""
import os, subprocess, sys
from pathlib import Path

SKIP = {"node_modules", "bin", "obj", "dist", "build", ".angular", "__pycache__", ".venv", "venv"}


def git(folder, *args):
    cmd = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", str(folder), *args]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout.strip() if r.returncode == 0 else None


def points_outside(folder, root):
    """A .git file (worktree or submodule) may point at another folder; do not follow it out of the project."""
    marker = folder / ".git"
    if not marker.is_file():
        return None
    target = marker.read_text(encoding="utf-8", errors="replace").removeprefix("gitdir:").strip()
    target = (folder / target).resolve()
    return None if target.is_relative_to(root) else target


def inspect(folder, root):
    name = folder.relative_to(root).as_posix() or "."
    outside = points_outside(folder, root)
    if outside:
        return f"{name}: NOT CHECKED, its git data is outside this project ({outside})"
    # A folder without its own .git shares a repository: count only what is under it.
    shared = not (folder / ".git").exists()
    only = ["--", "."] if shared else []
    status = git(folder, "status", "--porcelain", "--untracked-files=all", *only)
    if status is None:
        return f"{name}: NOT CHECKED, git could not read it"
    lines = status.splitlines()
    new = sum(l.startswith("??") for l in lines)
    branch = git(folder, "rev-parse", "--abbrev-ref", "HEAD") or "no commits yet"
    facts = [f"{len(lines) - new} changed and {new} new files not committed" if lines else "nothing uncommitted"]
    unpushed = git(folder, "rev-list", "--count", "HEAD", "--not", "--remotes", *only)
    if not git(folder, "remote"):
        facts.append("no remote: history exists only here")
    elif unpushed and unpushed != "0":
        facts.append(f"{unpushed} commits on no remote")
    behind = git(folder, "rev-list", "--count", "HEAD..@{upstream}", *only)
    if behind and behind != "0":
        facts.append(f"{behind} behind its remote")
    stashes = git(folder, "stash", "list")
    if stashes and not (folder / ".git").is_file():
        facts.append(f"{len(stashes.splitlines())} stashes" + (" in the shared repository" if shared else ""))
    return f"{name} [{branch}]: " + "; ".join(facts)


def main(start):
    root = Path(start).resolve()
    repos, loose = [], []
    for here, dirs, files in os.walk(root):
        here = Path(here)
        if ".git" in dirs or ".git" in files:
            repos.append(here)
        dirs[:] = [d for d in dirs if d not in SKIP and d != ".git"]
    top = git(root, "rev-parse", "--show-toplevel")
    if top and root not in repos:
        repos.append(root)
    elif not top:
        loose = sorted(p.name for p in root.iterdir()
                       if p.is_dir() and p.name not in SKIP | {".claude"} and not any(r.is_relative_to(p) for r in repos))
    for folder in sorted(repos):
        print(inspect(folder, root))
    if loose:
        print("not under git at all: " + ", ".join(loose))
    if not repos:
        print("No git folders found: nothing here has version history.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
