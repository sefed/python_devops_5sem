from itertools import islice


def batches(items, size):
    if size <= 0:
        raise ValueError("Размер партии должен быть положительным")

    iterator = iter(items)

    while True:

        batch = tuple(islice(iterator, size))


        if not batch:
            return

        yield batch

print(list(batches(iter([1, 2, 3, 4, 5]), 2)))

print(list(batches([None, 0, None], 2)))

source = iter([10, 20, 30])
g = batches(source, 2)
print(next(g))
print(next(source))

print(list(batches(iter([]), 2)))

print(list(batches(iter([1, 2, 3]), 1)))

print(list(batches(iter([1, 2, 3, 4]), 2)))

from itertools import count
infinite = count(1)
print(list(islice(batches(infinite, 3), 3)))