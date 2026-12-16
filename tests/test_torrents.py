from dirange.torrents import move_up


def make_release(root, name="Release"):
    release = root / name
    marker = release / "~Get Your Files Here !"
    marker.mkdir(parents=True)
    return release, marker


def test_contents_moved_up_and_marker_removed(tmp_path):
    release, marker = make_release(tmp_path)
    (marker / "Season 1").mkdir()
    (marker / "Season 1" / "ep.mkv").write_text("x")

    move_up(tmp_path, dry_run=False)

    assert (release / "Season 1" / "ep.mkv").exists()
    assert not marker.exists()


def test_already_empty_marker_is_removed(tmp_path):
    release, marker = make_release(tmp_path)
    move_up(tmp_path, dry_run=False)
    assert not marker.exists()
    assert release.exists()


def test_marker_with_files_is_kept(tmp_path):
    _, marker = make_release(tmp_path)
    (marker / "readme.txt").write_text("x")
    (marker / "Extras").mkdir()

    move_up(tmp_path, dry_run=False)

    assert (marker / "readme.txt").exists()
    assert marker.exists()


def test_name_collision_keeps_marker_and_content(tmp_path):
    release, marker = make_release(tmp_path)
    (release / "Extras").mkdir()
    (marker / "Extras").mkdir()

    move_up(tmp_path, dry_run=False)

    assert (marker / "Extras").exists()


def test_dry_run_changes_nothing(tmp_path):
    _, marker = make_release(tmp_path)
    (marker / "Extras").mkdir()

    move_up(tmp_path)

    assert (marker / "Extras").exists()
