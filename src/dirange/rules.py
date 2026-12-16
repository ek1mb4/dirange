"""Extension-to-folder rules: the single source of truth for categories."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

EXTENSIONS_TO_FOLDER_MAP: dict[str, frozenset[str]] = {
    "Pictures": frozenset(
        {
            ".jpg",
            ".jpeg",
            ".png",
            ".svg",
            ".avif",
            ".webp",
            ".gif",
            ".bmp",
            ".tiff",
            ".tif",
            ".ico",
            ".heic",
            ".raw",
        }
    ),
    "Music": frozenset(
        {
            ".mp3",
            ".flac",
            ".wav",
            ".m4a",
            ".m4b",
            ".aac",
            ".ogg",
            ".wma",
            ".opus",
            ".aiff",
            ".alac",
        }
    ),
    "Videos": frozenset(
        {
            ".mp4",
            ".mkv",
            ".mov",
            ".avi",
            ".webm",
            ".flv",
            ".m4v",
            ".wmv",
            ".mpg",
            ".mpeg",
            ".3gp",
            ".ts",
            ".vob",
        }
    ),
    "Documents": frozenset(
        {
            ".pdf",
            ".docx",
            ".doc",
            ".xml",
            ".txt",
            ".rtf",
            ".epub",
            ".mobi",
            ".xlsx",
            ".xls",
            ".csv",
            ".pptx",
            ".ppt",
            ".odt",
            ".ods",
            ".md",
            ".azw3",
        }
    ),
    "Software": frozenset(
        {
            ".exe",
            ".msi",
            ".bat",
            ".cmd",
            ".ps1",
            ".apk",
            ".iso",
            ".jar",
            ".appimage",
            ".deb",
        }
    ),
    "Compress": frozenset(
        {
            ".zip",
            ".tar",
            ".gz",
            ".rar",
            ".7z",
            ".bz2",
            ".xz",
            ".tgz",
            ".zst",
        }
    ),
}

BASE_FOLDERS: tuple[str, ...] = tuple(EXTENSIONS_TO_FOLDER_MAP)

# Fast reverse lookup: {'.jpg': 'Pictures', '.mp3': 'Music', ...}
EXTENSION_TO_FOLDER: dict[str, str] = {
    ext: folder for folder, extensions in EXTENSIONS_TO_FOLDER_MAP.items() for ext in extensions
}


def get_base_dir(file_extension: str) -> str | None:
    """Return the category folder for an extension, or None if unknown."""
    return EXTENSION_TO_FOLDER.get(file_extension.lower())


def dominant_category(dir_path: Path) -> str | None:
    """Return the category that most of the folder's files belong to.

    Only files directly inside the folder are counted, and files with an
    unknown extension are ignored. Returns None when the folder has no
    categorisable files, or when two categories tie for first place.
    """
    counts = Counter(
        category
        for entry in dir_path.iterdir()
        if entry.is_file() and (category := get_base_dir(entry.suffix)) is not None
    )
    top = counts.most_common(2)
    if not top or (len(top) == 2 and top[0][1] == top[1][1]):
        return None
    return top[0][0]
