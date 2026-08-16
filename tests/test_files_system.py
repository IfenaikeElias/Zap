from app.file_system_handler import collect_files


def test_collect_files_single_file(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("hello")

    result = collect_files([str(file)], False)

    assert result == [str(file)]


def test_collect_files_multiple_files(tmp_path):
    file1 = tmp_path / "one.txt"
    file2 = tmp_path / "two.txt"

    file1.write_text("one")
    file2.write_text("two")

    result = collect_files(
        [str(file1), str(file2)],
        False
    )

    assert set(result) == {str(file1), str(file2)}


def test_collect_files_recursive(tmp_path):
    directory = tmp_path / "files"
    directory.mkdir()

    file1 = directory / "one.txt"
    file2 = directory / "two.txt"

    file1.write_text("one")
    file2.write_text("two")

    result = collect_files(
        [str(directory)],
        True
    )

    assert set(result) == {str(file1), str(file2)}


def test_collect_files_nested_directories(tmp_path):
    directory = tmp_path / "files"
    nested = directory / "nested"

    nested.mkdir(parents=True)

    file = nested / "test.txt"
    file.write_text("hello")

    result = collect_files(
        [str(directory)],
        True
    )

    assert result == [str(file)]