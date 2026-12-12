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
    if target_path.lower() == "q":
        break

dir_path = Path(target_path)


img_formats = ['.jpg', '.png', '.jpeg','.svg','.avif','.webp']
audio_formats = ['.mp3','.flac','.wav','.m4b']
video_formats = ['.mp4','.mv','.webm','.avif','.flv','.m4v']
doc_formats = ['.pdf','.docx','.xml','.txt','.rtf','.epub','.mobi']
software_formats = ['.exe','.msi','.bat']

folders_formats = {'Pictures':img_formats,'Music': audio_formats,'Videos': video_formats,'Documents': doc_formats, 'Software': software_formats}

def get_base_dir(file_extension):
    for folder, formats in folders_formats.items():
        if file_extension in formats:
            return folder
    return None


for folder in folders_formats.keys():
    # Create base folders
    base_folder_path = dir_path / folder
    base_folder_path.mkdir(parents=True, exist_ok=True)

# Move the files to the folder
for file in dir_path.iterdir():
    if file.is_file() and get_base_dir(file.suffix) is not None:
       target_folder = get_base_dir(file.suffix)
       print(get_base_dir(file.suffix))
       shutil.move(file, dir_path.joinpath(target_folder, file.name))





