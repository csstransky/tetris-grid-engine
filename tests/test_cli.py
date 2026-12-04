import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_cli_prints_one_height_per_input_line() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "tetris")],
        input="Q0\nI0,I4,Q8\nT1,Z3,I4\nQ0,I2,I6,I0,I6,I6,Q2,Q4\n",
        text=True,
        capture_output=True,
        check=True,
        cwd=ROOT,
    )

    assert result.stdout == "2\n1\n4\n3\n"
    assert result.stderr == ""
