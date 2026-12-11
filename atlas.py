"""atlas

An agent should not open every file to learn a repo. atlas prints one page.

Standard library only. Reads the local tree. No network calls.
"""
import os
import sys

SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules", "dist", "build"}
SKIP_FILES = {".DS_Store"}


def _lines(path):
    try:
        with open(path, encoding="utf-8") as f:
            return sum(1 for _ in f)
    except (OSError, UnicodeError):
        return None


def map_tree(root):
    rows = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        rel = os.path.relpath(dirpath, root)
        prefix = "" if rel == "." else rel.replace("\\", "/") + "/"
        for name in sorted(filenames):
            if name in SKIP_FILES:
                continue
            path = os.path.join(dirpath, name)
            rows.append((prefix + name, _lines(path)))
    return rows


def render(rows):
    lines = [f"atlas: {len(rows)} files"]
    for name, n in rows:
        if n is None:
            lines.append(f"{name}  (binary)")
        else:
            lines.append(f"{name}  {n}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) > 1 or (argv and argv[0] in ("-h", "--help")):
        print("usage: python atlas.py [dir]")
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    root = argv[0] if argv else "."
    if not os.path.isdir(root):
        sys.stderr.write(f"atlas: not a directory: {root}\n")
        return 2
    sys.stdout.write(render(map_tree(root)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
