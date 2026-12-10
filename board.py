"""Print the kanban board from tasks/*.md frontmatter. Run: uv run board.py [@handle]

Each task file is owned by one person, so the board itself never causes merge conflicts.
With a handle, it also lists the open "Needs from others" lines that mention that handle.
"""

import sys
from pathlib import Path

LANES = ["doing", "blocked", "next", "done"]
PRIORITY = {"critical": "🔺", "high": "⏫", "medium": "🔼", "low": "🔽"}


def read_task(path: Path) -> tuple[dict, str]:
    text = path.read_text()
    _, front, body = text.split("---", 2)
    meta = {}
    for line in front.strip().splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip('"')
    return meta, body


def main() -> None:
    handle = sys.argv[1] if len(sys.argv) > 1 else None
    tasks = [read_task(p) for p in sorted(Path("tasks").glob("T*.md"))]
    for lane in LANES:
        rows = [m for m, _ in tasks if m.get("status") == lane]
        print(f"\n{lane.upper()} ({len(rows)})")
        for m in rows:
            prio = PRIORITY.get(m.get("priority", ""), " ")
            print(f"  {m['id']} {prio} {m['title']}  {m.get('owner', '')}")
    if handle:
        print(f"\nOPEN NEEDS FOR {handle}")
        for meta, body in tasks:
            needs = body.split("## Needs from others", 1)[-1].split("##", 1)[0]
            for line in needs.splitlines():
                if line.startswith("- [ ]") and handle in line:
                    print(f"  from {meta['id']} {meta.get('owner', '')}: {line[6:]}")


if __name__ == "__main__":
    main()
