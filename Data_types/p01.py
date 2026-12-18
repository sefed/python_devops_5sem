def clone_inventory(items: list[str]) -> list[str]:
    inventory = items.copy()
    return inventory

bag = ["меч"]
clone = bag
coins = 10
clone_coins = coins
clone.append("утка")
clone_coins += 5

bag = ["меч"]

copy1 = clone_inventory(bag)
copy2 = clone_inventory(bag)

copy1.append("утка")
copy2.append("щит")

print(bag)    # оригинал не тронут
print(copy1)  # изменения только в copy1
print(copy2)  # изменения только в copy2

print(copy1 is copy2)  # каждый вызов создаёт новый объект
print(copy1 is bag)    # False
print(copy2 is bag)    # False


