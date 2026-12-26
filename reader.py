from pathlib import Path


def iter_line(path: str):
    if not isinstance(path, str):
        raise TypeError("The file path should be a str")
    elif not path.strip():
        raise ValueError("The file path shouldn't be an empty string")

    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError("The file doesn't Exist")

    with file_path.open(encoding="utf-8") as file:
        for line in file:
            yield line


def line_counter(path: str):
    lines_count = 0
    for line in iter_line(path):
        lines_count += 1
    return lines_count
