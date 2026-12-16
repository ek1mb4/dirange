"""Plan and execute the reorganisation of a directory."""

from __future__ import annotations

import logging
import shutil
from dataclasses import dataclass
from pathlib import Path

from .rules import BASE_FOLDERS, dominant_category, get_base_dir

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Move:
    """A single planned move."""

    source: Path
    destination: Path


def plan_moves(root: Path) -> list[Move]:
    """Build the list of moves for ``root`` without touching the disk.

    Files go to the folder matching their extension. Sub-folders go to the
    category most of their files belong to (ties are left alone).
    """
    moves: list[Move] = []
    for entry in sorted(root.iterdir()):
        if entry.is_file():
            category = get_base_dir(entry.suffix)
        elif entry.is_dir() and entry.name not in BASE_FOLDERS:
            category = dominant_category(entry)
        else:
            continue

        if category is not None:
            moves.append(Move(entry, root / category / entry.name))
    return moves


def execute_moves(root: Path, moves: list[Move]) -> int:
    """Create the category folders and carry out ``moves``.

    Existing destinations are never overwritten, and one failing move does
    not stop the others. Returns the number of moves performed.
    """
    for folder in BASE_FOLDERS:
        (root / folder).mkdir(parents=True, exist_ok=True)

    done = 0
    for move in moves:
        if move.destination.exists():
            logger.warning("Skipped %s: %s already exists", move.source, move.destination)
            continue
        try:
            shutil.move(move.source, move.destination)
        except OSError as error:
            logger.error("Could not move %s: %s", move.source, error)
            continue
        logger.info("Moved %s -> %s", move.source, move.destination)
        done += 1
    return done
