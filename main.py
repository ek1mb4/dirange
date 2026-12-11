# This is the main pie we all supposed to eat. Right?
# Give a specific dir, give me a list of sudirectories and files within
import os
import sys
from pathlib import Path

dir_path = ""

while True:
    dir_path = input("Insert the directory path or q to quit: ").strip()
    if dir_path == "":
        continue
    if dir_path.lower() == "q":
        break

    if Path.exists(dir_path):
       for dir in Path(dir_path).iterdir():
           if dir.is_dir():
               split_dir_name = dir.name.split("]")
               if len(split_dir_name) > 1:
                   new_dir_name = split_dir_name[1].strip()
                   new_dir_path = dir.parent / new_dir_name
                   # Rename the dir name

                   print(f'To {split_dir_name[1]}')
                   try:
                       if new_dir_path.exists():
                           print(f'Skippe directory {new_dir_path}. ALready exists')
                           continue

                       print('Renaming directory.....')
                       dir.rename(new_dir_path)
                   except Exception as e:
                       print(e)


