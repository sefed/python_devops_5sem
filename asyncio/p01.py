
import asyncio
import time


order = [
    ("эспрессо", 0.3),
    ("чай", 0.2),
    ("какао", 0.4)
]


async def brew(name, delay):
    print("Готовим:", name)

    await asyncio.sleep(delay)

    print("Готов напиток:", name)

    return name


async def make_order(order, concurrent=False):
    results = []

    if concurrent is False:
        for name, delay in order:
            result = await brew(name, delay)
            results.append(result)

    else:
        tasks = []

        for name, delay in order:
            task = asyncio.create_task(brew(name, delay))
            tasks.append(task)


        for task in tasks:
            result = await task
            results.append(result)

    return results


async def main():
    # Проверяем последовательный режим
    start = time.perf_counter()

    result1 = await make_order(order)

    time1 = time.perf_counter() - start

    print("\nПоследовательный результат:", result1)
    print("Время:", round(time1, 3), "секунд")

    # Проверяем конкурентный режим
    start = time.perf_counter()

    result2 = await make_order(order, concurrent=True)

    time2 = time.perf_counter() - start

    print("\nКонкурентный результат:", result2)
    print("Время:", round(time2, 3), "секунд")


    assert result1 == ["эспрессо", "чай", "какао"]
    assert result2 == ["эспрессо", "чай", "какао"]

    assert await make_order([]) == []
    assert await make_order([], concurrent=True) == []

    assert await make_order([("кофе", 0)]) == ["кофе"]
    assert await make_order([("кофе", 0)], concurrent=True) == ["кофе"]

    assert await make_order(
        [("чай", 0), ("чай", 0)],
        concurrent=True
    ) == ["чай", "чай"]


asyncio.run(main())
