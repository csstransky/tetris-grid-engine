# Design notes

## Structure

```text
stdin
  |
  v
launcher -> CLI -> engine -> stdout
                    |
                    v
                  pieces
```

- `tetris` is a small root-level launcher, so the assessment can run it from a
  checkout without first installing the package.
- `pieces.py` stores the fixed orientations as immutable coordinate tuples.
- `engine.py` owns the board, gravity, collision checks, and complete-row
  removal. It creates a fresh board for each call.
- `cli.py` translates each input line into placements and prints only the
  resulting height.

## Deliberate trade-offs

- The board width is the single `BOARD_WIDTH = 10` constant. Piece placement
  raises `ValueError` if any occupied cell would cross the board edge. The
  assessment says inputs are legal, so this is a small invariant guard, not a
  separate validation subsystem.
- A list of rows containing booleans is sufficient for a 10-column board and
  makes occupancy and row clearing easy to inspect.
- There is no rotation, runtime dependency, plugin layer, or general-purpose
  Tetris framework. Those features are outside this assessment.
- Output remains plain: exactly one integer per input line, with no board
  rendering or diagnostic text on stdout.
