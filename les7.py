import pathlib
from pathlib import Path

current_directory = pathlib.Path(".")
for entry in current_directory.iterdir():
    print(entry)