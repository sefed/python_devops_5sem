from contextlib import nullcontext
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory


def event_log(target):
    if isinstance(target, (str, Path)):
        return open(target, "a", encoding="utf-8")
    return nullcontext(target)


def write_event(target, message):
    with event_log(target) as stream:
        stream.write(message + "\n")


if __name__ == "__main__":
    with TemporaryDirectory() as directory, StringIO() as buffer:
        folder = Path(directory)
        events = folder / "events.txt"
        events.write_text("Старт\n", encoding="utf-8")

        print("Примеры из задания:")
        write_event(str(events), "Финиш")
        assert events.read_text(encoding="utf-8") == "Старт\nФиниш\n"
        write_event(buffer, "Кот вошёл в чат")
        with event_log(buffer) as stream:
            assert stream is buffer
        assert not buffer.closed and buffer.getvalue() == "Кот вошёл в чат\n"

        for target in (str(events), buffer):
            try:
                with event_log(target) as stream:
                    raise ValueError("Ошибка внутри журнала.")
            except ValueError as error:
                print(error, "Поток закрыт:", stream.closed)
            else:
                raise AssertionError("Ожидался ValueError.")
            assert stream.closed is (target is not buffer)