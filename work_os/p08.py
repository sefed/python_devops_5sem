import asyncio
from contextlib import suppress


async def _stop_child(start):
    proc = await start
    with suppress(ProcessLookupError):
        proc.kill()
    await proc.communicate()


async def _finish_cleanup(start):
    cleanup = asyncio.create_task(_stop_child(start))
    cancelled = False
    while not cleanup.done():
        try:
            await asyncio.shield(cleanup)
        except asyncio.CancelledError:
            cancelled = True
    cleanup.result()
    if cancelled:
        raise asyncio.CancelledError


async def dispatch(jobs, limit, timeout):
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
        raise ValueError("limit должен быть целым числом не меньше 1")
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not timeout > 0:
        raise ValueError("timeout должен быть положительным числом")

    semaphore = asyncio.Semaphore(limit)

    async def run_job(label, cmd):
        async with semaphore:
            start = asyncio.create_task(asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            ))
            finished = False
            try:
                proc = await asyncio.shield(start)
                async with asyncio.timeout(timeout):
                    await proc.communicate()
                finished = True
            except TimeoutError:
                return label, "timeout"
            finally:
                if not finished:
                    await _finish_cleanup(start)

            if proc.returncode == 0:
                return label, "ok"
            return label, f"code:{proc.returncode}"

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(run_job(label, cmd)) for label, cmd in jobs]
    return [task.result() for task in tasks]


if __name__ == "__main__":
    import sys

    py = [sys.executable, "-c"]
    jobs = [
        ("birds", py + ["print(42)"]),
        ("bad", py + ["raise SystemExit(3)"]),
    ]
    print(asyncio.run(dispatch(jobs, 2, 2)))

    slow = ("slow", py + ["import time; time.sleep(10)"])
    print(asyncio.run(dispatch([slow, *jobs], 2, 0.2)))
