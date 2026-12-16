# Dirange

A small Python utility that organises a directory on Windows by moving files
into category folders (Pictures, Music, Videos, Documents, Software, Compress)
based on their extension. Sub-folders are moved to the category most of their
files belong to; folders with a tie or no recognised files are left alone.

Existing files are never overwritten, and a failing move does not stop the rest.

## Requirements

- Python 3.10+

## Installation

```powershell
git clone <repository-url>
cd dirange
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

## Usage

```powershell
dirange C:\path\to\folder --dry-run   # preview, changes nothing
dirange C:\path\to\folder             # organise
dirange                               # prompts for a path (q to quit)
python -m dirange --help
```

## Development

```powershell
pytest
ruff check .
```

Layout: `src/dirange/` holds the package (`rules.py` category map,
`organizer.py` planning and moving, `cli.py` entry point, `torrents.py`
torrent-folder helper); tests are in `tests/`.

## License

MIT. See the [LICENSE](LICENSE) file for details.
