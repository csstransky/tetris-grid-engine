# Tetris Grid Engine

A small Python CLI that simulates fixed-orientation tetrominoes falling into a
10-column grid. Each input line is a separate game; output is one final height
per line.

```sh
$ ./tetris < input.txt > output.txt
```

`input.txt`:

```
I0,I4,Q8
T1,Z3,I4
```

Each input line starts a new, empty board. These are the resulting states:

```text
Line 1: I0,I4,Q8 (height 1)
 +--------------------+
 |                    |
 |                    |
 |                    |
 |                [][]|
 +--------------------+
  0 1 2 3 4 5 6 7 8 9

Line 2: T1,Z3,I4 (height 4)
 +--------------------+
 |        [][][][]    |
 |      [][]          |
 |  [][][][][]        |
 |    []              |
 +--------------------+
  0 1 2 3 4 5 6 7 8 9
```

`output.txt`

```
1
4
```

## Run

The assessment input is in `inputs/input.txt`.

### Linux

```sh
chmod +x ./tetris
./tetris < inputs/input.txt
```

### macOS

The same shell command works on macOS:

```sh
chmod +x ./tetris
./tetris < inputs/input.txt
```

### Windows PowerShell

```powershell
Get-Content .\inputs\input.txt | py .\tetris
```

The CLI reads from standard input and writes only the resulting heights to
standard output. The engine has no runtime dependencies.

## Development

Requires Python 3.10 or newer. On Linux and macOS, create and activate a
virtual environment, then install the project with its development tools:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev]"
```

On Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

Run tests and lint (after activating the virtual environment):

```sh
python -m pytest
ruff check .
```

## Design

The `tetris` launcher delegates to the `tetris_engine` package. `pieces.py`
holds immutable piece geometry; `engine.py` owns the grid simulation; `cli.py`
handles stdin/stdout. The design is intentionally small: there is no rotation,
runtime dependency, or extra application layer. See [docs/design.md](docs/design.md)
for the structure and rationale.

The assignment PDF is kept locally in `docs/` but excluded from Git because it
is marked proprietary and confidential.
