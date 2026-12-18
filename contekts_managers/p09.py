import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def portal(log):
    await asyncio.sleep(0)
    gate = {"open": True}
    log.append("open")
    try:
        yield gate
    finally:
        await asyncio.sleep(0)
        gate["open"] = False
        log.append("close")


async def visitor(log, ready):
    async with portal(log) as gate:
        assert gate["open"]
        log.append("work")
        ready.set()
        await asyncio.Event().wait()


async def cancel_visitor(task):
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        assert task.cancelled()
    else:
        raise AssertionError("Ожидался CancelledError.")


async def main():
    print("Примеры из задания:")
    expected = ["open", "work", "close"]
    log = []
    async with portal(log) as gate:
        assert gate["open"]
        log.append("work")
    assert gate["open"] is False and log == expected

    log = []
    error = ValueError("Герой передумал.")
    try:
        async with portal(log) as gate:
            assert gate["open"]
            log.append("work")
            raise error
    except ValueError as caught:
        assert caught is error
    else:
        raise AssertionError("Ожидался ValueError.")
    assert gate["open"] is False and log == expected

    log = []
    ready = asyncio.Event()
    task = asyncio.create_task(visitor(log, ready))
    await ready.wait()
    await cancel_visitor(task)
    assert log == expected
    print("Портал закрылся при обычном выходе, ошибке и отмене.")


if __name__ == "__main__":
    asyncio.run(main())
