def parse_alert(line):
    parts = line.split()

    if len(parts) != 2:
        return None

    level, n = parts

    if level != "ALERT":
        return None

    try:
        m = int(n)
    except ValueError:
        return None

    if m < 0:
        return None
    return m

def first_alerts(lines, limit):
    if limit < 0:
        raise ValueError("Лимит не может быть отрицательным")
    if limit == 0:
        return

    cnt = 0

    for line in lines:
        m = parse_alert(line)

        if m is None or m < 100:
            continue

        yield m
        cnt += 1

        if cnt >= limit:
            return

# print(parse_alert("ALERT 0"))
# print(parse_alert("ALERT -5"))

source = iter([
 "INFO 999", "ALERT ???", "ALERT 80",
 "ALERT 140", "ALERT 210", "ALERT 999"
])

print(list(first_alerts(source, 2))) # [140, 210]
print(next(source)) # "ALERT 999"

print(list(first_alerts(iter([]), 5)))

print(parse_alert("ALERT 140 extra"))



source = iter(["ALERT 140", "ALERT 210"])
print(list(first_alerts(source, 0)))  # []
print(next(source))