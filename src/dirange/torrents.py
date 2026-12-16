"""Hoist content out of '~Get Your Files Here' folders left by torrent sites."""

from __future__ import annotations

import logging
import shutil
from pathlib import Path

logger = logging.getLogger(__name__)

MARKER = "~get your files here"


def _hoist(marker_dir: Path, *, dry_run: bool) -> bool:
    """Move the sub-folders of ``marker_dir`` up one level.

    Returns True when ``marker_dir`` is (or, in a dry run, would be) empty
    afterwards. Files are only reported, never moved, and sub-folders whose
    name already exists in the parent are left in place.
    """
    parent = marker_dir.parent
    leftover = 0
    for target in sorted(marker_dir.iterdir()):
        destination = parent / target.name
        if target.is_dir() and not destination.exists():
            logger.info("Move %s -> %s", target, parent)
            if not dry_run:
                try:
                    shutil.move(target, destination)
                except OSError as error:
                    logger.error("Could not move %s: %s", target, error)
                    leftover += 1
        else:
            logger.info("Left in place: %s", target)
            leftover += 1
    return leftover == 0


def move_up(path: Path, *, dry_run: bool = True) -> None:
    """Move the contents of marker folders up, then delete the emptied marker folder.

    A marker folder that is already empty is deleted too. One that still
    holds files, or sub-folders that could not be moved, is kept.
    """
    for folder in sorted(Path(path).iterdir()):
        if not folder.is_dir():
            continue
        for marker_dir in sorted(folder.iterdir()):
            if not marker_dir.is_dir() or MARKER not in marker_dir.name.lower():
                continue
            if not _hoist(marker_dir, dry_run=dry_run):
                continue
            logger.info("Remove empty folder %s", marker_dir)
            if not dry_run:
                try:
                    marker_dir.rmdir()
                except OSError as error:
                    logger.error("Could not remove %s: %s", marker_dir, error)
