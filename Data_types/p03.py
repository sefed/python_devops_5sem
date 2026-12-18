def portal_clock(seconds: int) -> tuple[int, int, int, int]:
    day = seconds // 86400
    seconds %= 86400

    hour = seconds // 3600
    seconds %= 3600

    minute = seconds // 60
    seconds %= 60

    result = (day, hour, minute, seconds)

    return result



print(portal_clock(90061))
print(portal_clock(-1))
print(portal_clock(0))
print(portal_clock(-86400))

print(portal_clock(10**100))
print(portal_clock(-10**100))