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


def line_counter(path: str, lines=None):
    lines_count = 0
    if lines is None:
        source = iter_line(path)
    else:
        source = lines
    for line in source:
        lines_count += 1
    return lines_count
