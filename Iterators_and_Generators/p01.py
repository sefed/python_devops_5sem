def loot_report(items):
    cnt = 0
    total = 0
    it = iter(items)
    for it in items:
        cnt += 1
        total += it
    return cnt, total

print(loot_report(iter([5, 10, 20]))) # (3, 35)
print(loot_report(x * 2 for x in range(3))) # (3, 6)
print(loot_report(iter([]))) # (0, 0)

print(loot_report([0, 0, 0]))  # (3, 0)
print(loot_report(x * 0 for x in range(5)))  # (5, 0)

it = iter([1, 2, 3])
list(it)  # [1, 2, 3]
print(loot_report(it))  # (0, 0)

# assistant = iter(coins)
# print(next(assistant))
# print(sum(coins))
# print(list(assistant))