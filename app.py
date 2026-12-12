import os
from pathlib import Path

for dir in Path("d:/files").iterdir():
    if dir.is_dir():
       print(dir)