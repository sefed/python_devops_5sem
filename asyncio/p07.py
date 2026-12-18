import asyncio


members = [
    ("маг", 0.4, False),
    ("танк", 0.1, True),
    ("лекарь", 0.6, False),
]


async def prepare(name, delay, fail, started, cleaned):
    try:
        started.append(name)
        print(name, "начал подготовку")

        await asyncio.sleep(delay)

        if fail:
            raise RuntimeError(name + ": ошибка подготовки")

        print(name, "готов")
        return name

    finally:
        cleaned.append(name)
        print(name, "выполнил очистку")


async def run_raid(members):
    started = []
    cleaned = []
    tasks = []

    try:
        async with asyncio.TaskGroup() as group:
            for name, delay, fail in members:
                task = group.create_task(
                    prepare(name, delay, fail, started, cleaned)
                )
                tasks.append(task)

    except* RuntimeError as errors:
        print("\nОбнаружены ошибки:")
        for error in errors.exceptions:
            print(error)

    # После выхода из TaskGroup задачи завершены или отменены
    print("\nНачали:", started)
    print("Очистка:", cleaned)

    assert sorted(cleaned) == sorted(started)
    assert len(cleaned) == len(set(cleaned))

    results = []
    for task in tasks:
        if task.cancelled():
            continue
        if task.exception() is not None:
            continue
        results.append(task.result())

    return results, started, cleaned


async def main():
    print("=== Рейд с ошибкой ===")

    results, started, cleaned = await run_raid(members)

    assert "танк" in started
    assert sorted(cleaned) == sorted(started)

    print("\n=== Рейд без ошибок ===")

    successful_members = [
        ("маг", 0.03, False),
        ("танк", 0.01, False),
        ("лекарь", 0.02, False),
    ]

    results2, started2, cleaned2 = await run_raid(successful_members)

    assert results2 == ["маг", "танк", "лекарь"]
    assert sorted(cleaned2) == sorted(started2)


asyncio.run(main())