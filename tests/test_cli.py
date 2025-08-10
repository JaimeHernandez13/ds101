from __future__ import annotations
import subprocess
import sys

def test_cli_runs():
    result = subprocess.run(
        [sys.executable, "-m", "ds101.cli"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "DS-101: entorno OK" in result.stdout
