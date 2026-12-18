import asyncio

tickets = 1


async def buy_broken():
    global tickets

    if tickets == 0:
        return False

    # Пауза между проверкой и списанием — окно для гонки.
    # Обе задачи успевают увидеть tickets == 1.
    await asyncio.sleep(0)

    tickets -= 1
    return True


async def demo_race():
    global tickets
    tickets = 1

    results = await asyncio.gather(
        buy_broken(),
        buy_broken(),
    )

    print("Результаты покупки:", results)
    print("Осталось билетов:", tickets)

    # Обе покупки успешны, хотя билет был один
    assert results == [True, True]
    assert tickets == -1

    print("Обнаружено состояние гонки!\n")



class TicketOffice:
    def __init__(self, tickets):
        self.tickets = tickets
        self._lock = asyncio.Lock()

    async def buy(self):
        async with self._lock:
            if self.tickets == 0:
                return False

            # Пауза оставлена намеренно: замок держится,
            # поэтому вторая задача не может войти, пока первая
            # не спишет билет.
            await asyncio.sleep(0)

            self.tickets -= 1
            return True


async def main():
    # ---- 1. Демонстрация гонки в сломанной кассе ----
    print("=== Сломанная касса ===")
    await demo_race()

    # ---- 2. Исправленная касса: 20 покупателей, 5 билетов ----
    print("=== Исправленная касса ===")

    office = TicketOffice(5)

    results = await asyncio.gather(
        *(office.buy() for _ in range(20))
    )

    print("Успешных покупок:", sum(results))
    print("Осталось билетов:", office.tickets)

    assert sum(results) == 5
    assert office.tickets == 0
    assert results.count(True) == 5
    assert results.count(False) == 15

asyncio.run(main())