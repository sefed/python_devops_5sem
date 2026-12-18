from itertools import islice


def loot_stream(items):
    if not items:
        raise ValueError("Список наград пуст")

    number = 1
    index = 0
    while True:
        yield (number, items[index])
        number += 1
        index = (index + 1) % len(items)



g = loot_stream(("меч", "утка"))
print(list(islice(g, 5)))
print(next(g))


try:
    g_empty = loot_stream(())
    next(g_empty)
except ValueError as e:
    print(f"Поймали ошибку: {e}")