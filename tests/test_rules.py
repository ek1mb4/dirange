from dirange.rules import BASE_FOLDERS, dominant_category, get_base_dir


def test_known_extension_maps_to_folder():
    assert get_base_dir(".jpg") == "Pictures"
    assert get_base_dir(".PDF") == "Documents"


def test_unknown_extension_returns_none():
    assert get_base_dir(".xyz") is None


def test_extensions_are_unique_across_folders():
    from dirange.rules import EXTENSIONS_TO_FOLDER_MAP

    total = sum(len(exts) for exts in EXTENSIONS_TO_FOLDER_MAP.values())
    assert total == len({e for exts in EXTENSIONS_TO_FOLDER_MAP.values() for e in exts})
    assert len(BASE_FOLDERS) == len(EXTENSIONS_TO_FOLDER_MAP)


def test_dominant_category_of_empty_dir_is_none(tmp_path):
    assert dominant_category(tmp_path) is None


def test_dominant_category_uses_majority_not_first_file(tmp_path):
    (tmp_path / "a.txt").write_text("x")
    for i in range(4):
        (tmp_path / f"song{i}.mp3").write_text("x")
    (tmp_path / "other.unknown").write_text("x")
    assert dominant_category(tmp_path) == "Music"


def test_dominant_category_tie_is_none(tmp_path):
    (tmp_path / "a.txt").write_text("x")
    (tmp_path / "b.mp3").write_text("x")
    assert dominant_category(tmp_path) is None
