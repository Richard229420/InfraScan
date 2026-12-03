import subprocess
import sys


def test_module_entrypoint() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "infrascan", "--version"],
        capture_output=True, text=True, timeout=10, check=False,
    )
    assert result.returncode == 0
    assert result.stdout.startswith("infrascan ")
