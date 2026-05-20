*This project has been created as part of the 42 curriculum by saikawakiruya.*

<!-- Replace "saikawakiruya" above with your real 42 login(s),
     comma-separated for a team. -->

# A-Maze-ing

## Description

A-Maze-ing is a configurable maze generator. It reads a configuration
file, generates a maze (optionally *perfect* — exactly one path between
entry and exit), embeds a visible **42** pattern, writes the maze and
its shortest solution to a file using a hexadecimal wall encoding, and
renders the result in the terminal with interactive controls.

The maze generation logic is isolated in the importable, pip-installable
[`mazegen`](./mazegen) package so it can be reused by other projects.

## Instructions

### Requirements

- Python 3.10 or later
- Tooling for linting/tests/build: `make install`

### Run

```bash
python3 a_maze_ing.py config.txt
```

`config.txt` is the only argument (any filename is accepted). The maze
is written to the file named by `OUTPUT_FILE` and then rendered in the
terminal. On a TTY the renderer accepts:

| Key | Action |
|-----|--------|
| `r` | Regenerate a new maze |
| `p` | Show/hide the shortest path |
| `c` | Cycle the wall colour |
| `q` | Quit |

### Make targets

```bash
make install      # install flake8, mypy, pytest, build
make run           # python3 a_maze_ing.py config.txt
make debug         # run under pdb
make clean         # remove caches and generated files
make lint          # flake8 . + mypy . (subject flags)
make lint-strict   # flake8 . + mypy . --strict
make test          # pytest
```

### Validate the output

The bundled, subject-provided `output_validator.py` checks that every
pair of neighbouring cells encodes their shared wall coherently:

```bash
python3 output_validator.py maze.txt
```

No output means the wall encoding is coherent. (This script only checks
neighbour-wall coherence; borders, connectivity, perfectness, the `42`
pattern and the path are guaranteed by `mazegen` and its test suite.)

### Build the reusable package

```bash
python3 -m venv .venv && . .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install build
python3 -m build                  # creates dist/mazegen-1.0.0-*
cp dist/mazegen-1.0.0-py3-none-any.whl .        # committed at repo root
pip install mazegen-1.0.0-py3-none-any.whl
```

## Configuration file format

One `KEY=VALUE` per line. Empty lines and lines starting with `#` are
ignored. Keys are case-insensitive.

### Mandatory keys

| Key | Description | Format / type | Example |
|-----|-------------|---------------|---------|
| `WIDTH` | Maze width in cells | int ≥ 1 | `WIDTH=20` |
| `HEIGHT` | Maze height in cells | int ≥ 1 | `HEIGHT=15` |
| `ENTRY` | Entry cell | `x,y`, on border | `ENTRY=0,0` |
| `EXIT` | Exit cell | `x,y`, on border, ≠ ENTRY | `EXIT=19,14` |
| `OUTPUT_FILE` | Output filename | non-empty string | `OUTPUT_FILE=maze.txt` |
| `PERFECT` | Perfect maze? | `True`/`False` | `PERFECT=True` |

### Optional keys

| Key | Description | Default |
|-----|-------------|---------|
| `SEED` | Random seed for reproducibility | random (the used seed is printed) |
| `ALGORITHM` | `backtracker` / `prim` / `kruskal` | `backtracker` |
| `DISPLAY` | `terminal` / `mlx` | `terminal` |

Coordinate system: `(0,0)` is the top-left cell, `x` grows right,
`y` grows down. Entry and exit must be border cells; the outer
perimeter is fully walled (the path runs internally between the entry
and exit cells).

### Wall encoding (output file)

One hexadecimal digit per cell, `bit0=N, bit1=E, bit2=S, bit3=W`,
where `1` means a **closed** wall. Cells are written row by row, one
maze row per line. After an empty line come three lines: the entry
`x,y`, the exit `x,y`, and the shortest path as a string of
`N`/`E`/`S`/`W`. Every line ends with `\n`.

## Algorithm

The default generation algorithm is the **recursive backtracker**
(randomized depth-first search). `prim` (randomized Prim) and
`kruskal` (randomized Kruskal) are also available via `ALGORITHM`.

### Why the recursive backtracker

- It produces a **perfect maze** (a spanning tree) by construction, so
  `PERFECT=True` is satisfied with exactly one path between any two
  cells — and a fully open 3×3 area is mathematically impossible in a
  spanning tree, so the "corridors ≤ 2 cells wide" rule holds for free.
- It is simple, fast and iterative (an explicit stack, so it does not
  hit Python's recursion limit on large mazes).
- It yields long, winding corridors that look good when rendered.

For `PERFECT=False`, a perfect maze is generated first and then a
fraction of extra walls is removed to introduce loops; each removal is
skipped if it would create a fully open 3×3 block, keeping corridors at
most two cells wide.

The mandatory **42** pattern is drawn with fully closed cells excluded
from carving and from the solver; remaining cells are then checked for
full connectivity (no isolated cell). If the maze is too small for the
pattern, a warning is printed and the maze is generated without it.

## Reusable code

The entire `mazegen/` package is reusable and has **no I/O or CLI
dependency**:

```python
from mazegen import MazeGenerator

gen = MazeGenerator(20, 15, entry=(0, 0), exit=(19, 14),
                     perfect=True, seed=42)
gen.generate()
grid = gen.grid          # list[list[int]] wall masks
path = gen.solution      # ['E', 'S', 'E', ...]
rows = gen.to_hex_rows() # ['F9..', ...]
seed = gen.used_seed     # reproduce the same maze later
```

It is packaged via `pyproject.toml` (build backend: hatchling) and the
built wheel is committed at the repository root, as required by the
subject. Custom parameters (size, entry/exit, `perfect`, `seed`,
`algorithm`) are passed to the constructor; the generated structure and
a solution are exposed through the `grid`, `solution`, `blocked` and
`to_hex_rows()` members.

## Resources

- Jamis Buck, *Mazes for Programmers* — maze algorithms overview.
- Wikipedia: *Maze generation algorithm* (recursive backtracker,
  randomized Prim, randomized Kruskal).
- Graph theory: a perfect maze is a spanning tree of the grid graph.

### Use of AI

AI assistance was used to:

- draft this implementation specification (`SPEC.md`) from the subject
  PDF and to structure the package layout;
- generate first-pass implementations of the carving algorithms,
  constraint checks and the CLI/render layers, all of which were then
  reviewed, tested against `output_validator.py` and a pytest suite,
  and adjusted.

No code was used without being read, tested and understood.

## Team and project management

> Single-author project. Adjust this section for a team.

- **Roles**: design, implementation, testing and documentation by the
  author.
- **Planning and how it evolved**: the subject was first turned into a
  written spec (`SPEC.md`); the package boundary (`mazegen` vs `app`)
  was fixed early to satisfy the reusability requirement; the `42`
  pattern and the "no 3×3 open area" rule were the parts that needed
  the most iteration.
- **What worked well**: choosing the recursive backtracker made the
  "perfect" and "≤ 2-cell corridors" requirements fall out naturally;
  isolating `mazegen` made it independently testable.
- **What could be improved**: a native MLX renderer (currently the
  terminal renderer is used; MLX is an optional extra), and richer
  configuration validation messages.
- **Tools**: Python 3.10+, flake8, mypy, pytest, hatchling, git.
