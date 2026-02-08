from smolagents import tool

from pathlib import Path

import os

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

@tool
def listfiles(filepath:str) -> list:
    """
    lists files in a directory.
    Args:
        filepath(str): Path to the directory to list files.:
    """
    try:
        path = BASE_DIR / filepath
        x = os.listdir(path)
        print("using tool to list files, found this: ", x)
        return x
    except Exception as e:
        print(e)
        return "<ERROR>"


@tool
def readfile(filepath:str) -> str:
    """
    reads the content of a file and returns the content as a string.
    Args:
        filepath (str): Path to the file to read.
    """
    path = BASE_DIR / filepath

    print("using tool to read:", path)
    try:
        return Path(path).read_text()
    except Exception as e:
        print(e)
        return "<ERROR>"

@tool
def writefile(filepath:str, python_code: str) -> str:
    """
    Writes translated Python code to disk.
    Args:
        python_code (str): Python source code.
        filepath (str): Path to the file to write.
    """
    print("using tool to write the python code:", python_code)
    try:
        path = BASE_DIR / filepath
        Path(path).write_text(python_code)
        return "<SUCCESS>"
    except Exception as e:
        print(e)
        return "<ERROR>"