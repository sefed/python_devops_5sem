class LabDoor:
    def __init__(self, name, log):
        self.name = name
        self.log = log
        self.is_open = False

    def __enter__(self):
        if self.is_open:
            raise RuntimeError(f"Дверь {self.name} уже открыта.")
        self.is_open = True
        self.log.append(f"open:{self.name}")
        return self

    def __exit__(self, exc_type, exc, traceback):
        self.is_open = False
        self.log.append(f"close:{self.name}")
        return False


if __name__ == "__main__":
    print("Примеры из задания:")
    log = []
    door_a = LabDoor("A", log)
    assert not door_a.is_open
    for attempt in range(2):
        with door_a as door:
            assert door is door_a and door.is_open
        assert not door_a.is_open
    assert log == ["open:A", "close:A", "open:A", "close:A"]
    print("Два последовательных входа:", log)

    log.clear()
    door_b = LabDoor("B", log)
    error = ValueError("В лабораторию принесли печенье.")
    try:
        with door_a:
            with door_b:
                raise error
    except ValueError as caught:
        assert caught is error
    else:
        raise AssertionError("Ожидался ValueError.")
    assert not door_a.is_open and not door_b.is_open
    assert log == ["open:A", "open:B", "close:B", "close:A"]
    print("Две двери при ошибке:", log)
