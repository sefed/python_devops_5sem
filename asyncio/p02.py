import asyncio


routes = [
    ("Борис", 0.30, 40),
    ("Кот", 0.05, 7),
    ("Зоя", 0.15, 25)
]


async def scout(name, delay, gold, finished):
    await asyncio.sleep(delay)

    finished.append(name)

    return name, gold


async def collect_report(routes):
    finished = []

    report = await asyncio.gather(
        *[
            scout(name, delay, gold, finished)
            for name, delay, gold in routes
        ]
    )

    return report, finished


async def main():
    report, finished = await collect_report(routes)

    print("Отчёт:", report)
    print("Порядок возвращения:", finished)

    # Проверяем порядок отчёта
    assert report == [
        ("Борис", 40),
        ("Кот", 7),
        ("Зоя", 25)
    ]

    # Кот возвращается первым, Борис последним
    assert finished == ["Кот", "Зоя", "Борис"]


asyncio.run(main())
