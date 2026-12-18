import asyncio

passengers = [
    "Гоблин-" + str(i)
    for i in range(1, 9)
]


async def teleport_all(passengers, limit=3):
    if limit < 1:
        raise ValueError("Лимит должен быть не меньше 1")

    semaphore = asyncio.Semaphore(limit)

    arrived = [None] * len(passengers)

    active = 0
    peak = 0

    async def teleport(index, name):
        nonlocal active, peak

        async with semaphore:
            active += 1

            if active > peak:
                peak = active

            try:
                print(name, "вошёл в портал")

                await asyncio.sleep(0.1)

                print(name, "прибыл")

                arrived[index] = name

            finally:
                active -= 1

    tasks = []

    for index, name in enumerate(passengers):
        task = asyncio.create_task(teleport(index, name))
        tasks.append(task)

    await asyncio.gather(*tasks)

    return arrived, peak


async def main():
    # Проверяем лимит 3
    arrived, peak = await teleport_all(passengers, limit=3)

    print("\nПрибывшие:", arrived)
    print("Максимум внутри:", peak)

    assert arrived == passengers
    assert 1 < peak <= 3

asyncio.run(main())
