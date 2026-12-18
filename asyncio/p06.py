import asyncio
import time


def stamp_report():
    time.sleep(0.6)
    return "справка: дракон жив"


async def pulse():
    for number in range(6):
        print("пульс", number)
        await asyncio.sleep(0.1)


async def main_blocking():
    print("\n=== Блокирующий вариант ===")

    start = time.perf_counter()

    pulse_task = asyncio.create_task(pulse())

    report = stamp_report()

    print(report)

    await pulse_task

    elapsed = time.perf_counter() - start

    print("Время блокирующего варианта:", round(elapsed, 3))


async def main_thread():
    print("\n=== Вариант с to_thread ===")

    start = time.perf_counter()

    pulse_task = asyncio.create_task(pulse())

    report = await asyncio.to_thread(stamp_report)

    print(report)

    await pulse_task

    elapsed = time.perf_counter() - start

    print("Время варианта с to_thread:", round(elapsed, 3))


async def main():
    await main_blocking()
    await main_thread()



asyncio.run(main())
