import os
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory


@contextmanager
def draft_report(path):
    destination = Path(path)
    with TemporaryDirectory(dir=destination.parent) as directory:
        draft_path = Path(directory) / "draft.txt"
        with draft_path.open("w", encoding="utf-8") as file:
            yield file
        os.replace(draft_path, destination)


def check_failed_draft(path):
    error = ValueError("Писарь ушёл на обед.")
    try:
        with draft_report(path) as file:
            draft_path = Path(file.name)
            file.write("Только начало...")
            raise error
    except ValueError as caught:
        assert caught is error
    else:
        raise AssertionError("Ожидался ValueError.")
    assert file.closed and not draft_path.parent.exists()


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        report = Path(directory) / "report.txt"
        old_report = "Старая версия\n"
        report.write_text(old_report, encoding="utf-8")

        print("Примеры из задания:")
        check_failed_draft(str(report))
        assert report.read_text(encoding="utf-8") == old_report
        print("При ошибке старый отчёт остался без изменений.")

        with draft_report(report) as file:
            draft_path = Path(file.name)
            file.write("Все драконы посчитаны.\n")
            assert report.read_text(encoding="utf-8") == old_report
        assert file.closed and not draft_path.parent.exists()
        assert report.read_text(encoding="utf-8") == "Все драконы посчитаны.\n"
        print("Новый отчёт появился только после выхода из with.")
