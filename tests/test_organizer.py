from dirange.cli import main
from dirange.organizer import execute_moves, plan_moves


def make_tree(root):
    (root / "a.jpg").write_text("x")
    (root / "b.mp3").write_text("x")
    (root / "c.unknown").write_text("x")
    album = root / "album"
    album.mkdir()
    (album / "song.flac").write_text("x")
    (root / "empty").mkdir()


def test_plan_does_not_touch_disk(tmp_path):
    make_tree(tmp_path)
    moves = plan_moves(tmp_path)
    assert {m.source.name for m in moves} == {"a.jpg", "b.mp3", "album"}
    assert not (tmp_path / "Pictures").exists()


def test_execute_moves_files_and_folders(tmp_path):
    make_tree(tmp_path)
    assert execute_moves(tmp_path, plan_moves(tmp_path)) == 3
    assert (tmp_path / "Pictures" / "a.jpg").exists()
    assert (tmp_path / "Music" / "album" / "song.flac").exists()
    assert (tmp_path / "c.unknown").exists()
    assert (tmp_path / "empty").exists()


def test_existing_destination_is_not_overwritten(tmp_path):
    (tmp_path / "Pictures").mkdir()
    (tmp_path / "Pictures" / "a.jpg").write_text("old")
    (tmp_path / "a.jpg").write_text("new")
    assert execute_moves(tmp_path, plan_moves(tmp_path)) == 0
    assert (tmp_path / "Pictures" / "a.jpg").read_text() == "old"
    assert (tmp_path / "a.jpg").exists()


def test_cli_dry_run_changes_nothing(tmp_path):
    make_tree(tmp_path)
    assert main([str(tmp_path), "--dry-run"]) == 0
    assert not (tmp_path / "Pictures").exists()


def test_cli_rejects_missing_directory(tmp_path):
    assert main([str(tmp_path / "nope")]) == 2
