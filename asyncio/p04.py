import asyncio


services = [
    ("сайт", 0.05, "ok"),
    ("оракул", 1.00, "ok"),
    ("почта", 0.03, "error")
]


async def probe(name, delay, mode):
    await asyncio.sleep(delay)

    if mode == "ok":
        return "pong"

    if mode == "error":
        raise ConnectionError("Ошибка соединения")

    raise ValueError("Неизвестный режим")


async def check_one(service, timeout=0.2):
    name, delay, mode = service

    try:
        async with asyncio.timeout(timeout):
            await probe(name, delay, mode)

        return name, "OK"

    except TimeoutError:
        return name, "TIMEOUT"

    except ConnectionError:
        return name, "ERROR"


async def audit(services, timeout=0.2):
    results = await asyncio.gather(
        *[
            check_one(service, timeout)
            for service in services
        ]
    )

    return results


async def main():
    result = await audit(services, timeout=0.2)

    print("Основной отчёт:")
    for item in result:
        print(item)

    assert result == [
        ("сайт", "OK"),
        ("оракул", "TIMEOUT"),
        ("почта", "ERROR")
    ]


asyncio.run(main())
