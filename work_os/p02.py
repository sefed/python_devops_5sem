import os
import stat
from pathlib import Path


def _raise_walk_error(error):
    raise error


def small_files(root):
    root = Path(root)
    if stat.S_ISLNK(root.lstat().st_mode):    # lstat() выдаст FileNotFoundError при отсутсвии пути
        return []

    matches = []
    for folder, dirs, names in os.walk(root, onerror=_raise_walk_error, followlinks=False):
        dirs[:] = [name for name in dirs if name != "noise"]
        for name in names:
            path = Path(folder) / name
            if path.suffix.lower() != ".song":
                continue
            info = path.lstat()
            if stat.S_ISREG(info.st_mode) and info.st_size <= 11:
                matches.append((path.relative_to(root).as_posix(), info.st_size))

    return sorted(matches, key=lambda item: (item[1], item[0]))

if __name__ == "__main__":
    data = Path(__file__).resolve().parent / "data" / "02"
    print(small_files(data / "in"))
