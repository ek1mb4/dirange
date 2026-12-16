"""Command-line interface for dirange."""

from __future__ import annotations

import argparse
import logging
import sys
from collections.abc import Sequence
from pathlib import Path

from . import __version__
from .organizer import execute_moves, plan_moves


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dirange",
        description="Organise a directory into category folders by file extension.",
    )
    parser.add_argument("path", nargs="?", type=Path, help="directory to organise")
    parser.add_argument(
        "-n", "--dry-run", action="store_true", help="show what would move, change nothing"
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="log every move")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def _ask_for_path() -> Path | None:
    """Prompt until a path is given. Returns None if the user quits."""
    while True:
        answer = input("Insert the directory path or q to quit: ").strip()
        if answer.lower() == "q":
            return None
        if answer:
            return Path(answer)


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.INFO if args.verbose or args.dry_run else logging.WARNING,
        format="%(message)s",
    )

    path = args.path if args.path is not None else _ask_for_path()
    if path is None:
        return 0
    if not path.is_dir():
        print(f"dirange: not a directory: {path}", file=sys.stderr)
        return 2

    moves = plan_moves(path)
    if args.dry_run:
        for move in moves:
            print(f"{move.source} -> {move.destination}")
        print(f"{len(moves)} move(s) planned (dry run, nothing changed).")
        return 0

    done = execute_moves(path, moves)
    print(f"{done} of {len(moves)} move(s) done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
