from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch


def merge_scrolls(paths, destination):
    with ExitStack() as stack:
        sources = [
            stack.enter_context(open(path, encoding="utf-8", newline=""))
            for path in paths
        ]
        output = stack.enter_context(open(destination, "w", encoding="utf-8", newline=""))
        for source in sources:
            for line in source:
                output.write(line)


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        folder = Path(directory)
        first = folder / "a.txt"
        second = folder / "b.txt"
        destination = folder / "all.txt"
        first.write_text("Меч +1\n", encoding="utf-8")
        second.write_text("Печенье +2\n", encoding="utf-8")
        yesterday = "Вчерашняя сводка\n"
        destination.write_text(yesterday, encoding="utf-8")

        print("Примеры из задания:")
        merge_scrolls([first, second], destination)
        assert destination.read_text(encoding="utf-8") == "Меч +1\nПеченье +2\n"
        merge_scrolls([], destination)
        assert destination.read_text(encoding="utf-8") == ""
        destination.write_text(yesterday, encoding="utf-8")

        opened = []
        original_open = open

        def record_open(*args, **kwargs):
            file = original_open(*args, **kwargs)
            opened.append(file)
            return file

        with patch(f"{__name__}.open", create=True, side_effect=record_open):
            try:
                merge_scrolls([first, folder / "missing.txt"], destination)
            except FileNotFoundError:
                assert len(opened) == 1 and opened[0].closed
            else:
                raise AssertionError("Ожидался FileNotFoundError.")
        assert destination.read_text(encoding="utf-8") == yesterday
        print("Второй свиток не найден: первый закрыт, прежняя сводка сохранена.")
