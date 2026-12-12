# This is the main pie we all supposed to eat. Right?
# Give a specific dir, give me a list of sudirectories and files within
import os
import sys
from pathlib import Path
import shutil

target_path = ''

while True:
    target_path = input("Insert the directory path or q to quit: ").strip()

    if target_path == "":
        continue
    if target_path.lower() == "q" or target_path:
        break

dir_path = Path(target_path)


extensions_to_folder_map = {
    "Pictures": {
        ".jpg", ".jpeg", ".png", ".svg", ".avif", ".webp",
        ".gif", ".bmp", ".tiff", ".tif", ".ico", ".heic", ".raw"
    },
    "Music": {
        ".mp3", ".flac", ".wav", ".m4a", ".m4b",
        ".aac", ".ogg", ".wma", ".opus", ".aiff", ".alac"
    },
    "Videos": {
        ".mp4", ".mkv", ".mov", ".avi", ".webm", ".flv", ".m4v",
        ".wmv", ".mpg", ".mpeg", ".3gp", ".ts", ".vob"
    },
    "Documents": {
        ".pdf", ".docx", ".doc", ".xml", ".txt", ".rtf", ".epub", ".mobi",
        ".xlsx", ".xls", ".csv", ".pptx", ".ppt", ".odt", ".ods", ".md", ".azw3"
    },
    "Software": {
        ".exe", ".msi", ".bat",
        ".cmd", ".ps1", ".apk", ".iso", ".jar", ".appimage", ".deb"
    },
    "Compress": {
        ".zip", ".tar", ".gz", ".rar", ".7z",
        ".bz2", ".xz", ".tgz", ".zst"
    },
}

# Fast reverse lookup map: {'.jpg': 'Pictures', '.mp3': 'Music', ...}
extension_to_folder = {
    ext: folder
    for folder, extensions in extensions_to_folder_map.items()
    for ext in extensions
}


base_folders = list(extensions_to_folder_map.keys())

def get_base_dir(file_extension):
    for folder, formats in extensions_to_folder_map.items():
        if file_extension in formats:
            return folder
    return None

def dir_has_file(dir_path):
    return any(file.is_file() for file in dir_path.iterdir())

def first_file_extension(dir_path):
        return [file.suffix for file in dir_path.iterdir() if file.is_file()][0]



for folder in extensions_to_folder_map.keys():
    # Create base folders
    base_folder_path = dir_path / folder
    base_folder_path.mkdir(parents=True, exist_ok=True)

# Move the files to the folder
for entry in dir_path.iterdir():
    if entry.is_file():
#print('File: ', entry.name)
         if get_base_dir(entry.suffix) is not None:
                target_folder = get_base_dir(entry.suffix)
               # print(get_base_dir(entry.suffix))
                shutil.move(entry, dir_path.joinpath(target_folder, entry.name))

    if (
            entry.is_dir()
            and dir_has_file(entry)
            and get_base_dir(first_file_extension(entry)) is not None
            and entry.name not in base_folders
        ):

            if dir_has_file(entry) and get_base_dir(first_file_extension(entry)) is not None:
                target_folder = get_base_dir(first_file_extension(entry))
                shutil.move(entry, dir_path.joinpath(target_folder))






