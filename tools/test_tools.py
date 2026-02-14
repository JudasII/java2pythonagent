import subprocess
from pathlib import Path
from smolagents import tool

BASE_DIR = Path(__file__).resolve().parent.parent

@tool
def run_tests(filepath: str)->dict:
    """
    run all tests in a file.
    Args:
        filepath(str): Path to the file to run tests.
    """
    path = BASE_DIR / filepath
    print("running tests from", path)
    result = subprocess.run(
        ["pytest", path, "-q", "--disable-warnings", "--maxfail=1"],
        capture_output=True,
        text=True
    )

    return {
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr
    }
