# atlas

Opening every file to learn a repo wastes the turn. atlas prints one page: path and line count.

```
python atlas.py .
```

```
atlas: 5 files
.gitignore  4
LICENSE  21
ROADMAP.md  15
atlas.py  60
test_atlas.py  26
```

A file that is not UTF-8 is marked `(binary)`. Directories named `.git`, `__pycache__`, `.venv`, `node_modules`, `dist`, and `build` are skipped. With no argument, atlas walks the current directory.

```
python -m unittest test_atlas.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a one-line summary of the README and the tests at the top, and a depth limit.
