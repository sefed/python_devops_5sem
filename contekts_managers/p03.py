from contextlib import contextmanager


@contextmanager
def temporary_settings(settings, **changes):
    missing = object()
    previous = {key: settings.get(key, missing) for key in changes}
    settings.update(changes)
    try:
        yield settings
    finally:
        for key, value in previous.items():
            if value is missing:
                settings.pop(key, None)
            else:
                settings[key] = value


if __name__ == "__main__":
    print("Примеры из задания:")
    settings = {"sound": 70, "mode": "normal"}
    with temporary_settings(settings, sound=0, invisible=True) as active:
        assert active is settings
        assert settings["sound"] == 0 and settings["invisible"] is True
        settings["coins"] = 10
    expected = {"sound": 70, "mode": "normal", "coins": 10}
    assert settings == expected
    print("Настройки восстановились, монеты остались:", settings)

    try:
        with temporary_settings(settings, sound=0, invisible=True):
            raise ValueError("Игра прервалась.")
    except ValueError as error:
        print("Ошибка дошла до вызывающего кода:", error)
    else:
        raise AssertionError("Ожидался ValueError.")
    assert settings == expected

