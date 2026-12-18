def piggy_bank(start=0):
    balance = start

    while True:
        command = yield balance

        if command is None:
            continue

        if command == "stop":
            return balance

        if isinstance(command, int):
            new_balance = balance + command
            if new_balance >= 0:
                balance = new_balance


bank = piggy_bank(5)
print(next(bank))       # 5
print(bank.send(10))    # 15
print(bank.send(-20))   # 15 (кредит не выдан)
print(bank.send(-4))    # 11
print(next(bank))       # 11
try:
    bank.send("stop")
except StopIteration as e:
    print(f"Финальный баланс: {e.value}")  # 11

print(next(bank, "stopped"))
