import asyncio


STOP = object()


async def parcels(n):

    for number in range(1, n + 1):
        await asyncio.sleep(0.01)
        yield number


async def deliver(number):

    await asyncio.sleep(0.05)

    if number % 5 == 0:
        raise ValueError("посылка шипит")

    return "OK"




async def worker(queue, results):

    while True:
        item = await queue.get()

        # С этого момента элемент «взят» — task_done() обязателен.
        try:
            if item is STOP:
                return

            try:
                status = await deliver(item)
            except ValueError:
                status = "ERROR"

            # Ключи уникальны (каждая посылка обрабатывается один раз)
            results[item] = status

        finally:
            queue.task_done()


# ============================================================
# Оркестрация
# ============================================================

async def dispatch(n, workers=2, capacity=3):
    if n < 0:
        raise ValueError("n не может быть отрицательным")
    if workers < 1:
        raise ValueError("workers должен быть не меньше 1")
    if capacity < 1:
        raise ValueError("capacity должен быть не меньше 1")

    queue = asyncio.Queue(maxsize=capacity)
    results = {}

    async with asyncio.TaskGroup() as group:
        for _ in range(workers):
            group.create_task(worker(queue, results))

        async for number in parcels(n):
            await queue.put(number)

        for _ in range(workers):
            try:
                queue.put_nowait(STOP)
            except asyncio.QueueFull:
                await queue.put(STOP)

        await queue.join()

    return results


async def main():
    result = await dispatch(12)

    print("Результаты доставки:")
    for number in sorted(result):
        print(number, result[number])

    assert len(result) == 12
    assert sorted(
        k for k, v in result.items() if v == "ERROR"
    ) == [5, 10]
    assert list(result.values()).count("OK") == 10

    assert await dispatch(0) == {}


    assert await dispatch(1) == {1: "OK"}
asyncio.run(main())