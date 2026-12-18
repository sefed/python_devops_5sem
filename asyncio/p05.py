import asyncio


scenarios = {
    "сундук": ["temporary", "temporary", "ok"],
    "замок":  ["forbidden"],
    "мост":   ["temporary", "temporary", "temporary"],
}


async def request(name, attempt):
    await asyncio.sleep(0.03)

    answers = scenarios[name]

    index = min(attempt - 1, len(answers) - 1)
    answer = answers[index]

    if answer == "ok":
        return "добыча: " + name

    if answer == "temporary":
        raise ConnectionError("Временная ошибка")

    if answer == "forbidden":
        raise PermissionError("Нет доступа")

    raise ValueError(f"Неизвестный режим: {answer!r}")


async def retry(name, attempts=3, base_delay=0.05):
    if attempts < 1:
        raise ValueError("Число попыток должно быть не меньше 1")

    attempt_log = []

    for attempt in range(1, attempts + 1):
        attempt_log.append(attempt)

        try:
            result = await request(name, attempt)
            return result, attempt_log

        except ConnectionError:
            if attempt == attempts:
                raise

            delay = base_delay * (2 ** (attempt - 1))
            await asyncio.sleep(delay)

    assert False, "Неожиданное завершение retry"


async def main():
    result, log = await retry("сундук")
    print("Результат:", result)
    print("Журнал:", log)

    assert result == "добыча: сундук"
    assert log == [1, 2, 3]

    try:
        await retry("замок")
    except PermissionError:
        print("Доступ запрещён")

    # Мост: все попытки временные, ConnectionError после последней
    try:
        await retry("мост")
    except ConnectionError:
        print("Все попытки исчерпаны")


asyncio.run(main())