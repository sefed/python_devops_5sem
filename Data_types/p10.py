def raid_audit(alpha, beta, required):
    return (
        frozenset(alpha & beta),
        frozenset(alpha | beta) - (alpha & beta),
        frozenset(required - (alpha | beta)),
    )


result = raid_audit(
    {"танк", "маг"},
    {"маг", "лекарь"},
    {"танк", "лекарь", "бард"},
)
print(result)


cache = {result: "состав проверен"}
print(cache[result])  

print(raid_audit(set(), set(), {"танк"}))

print(raid_audit({"маг", "танк"}, {"маг", "танк"}, {"бард"}))

print(raid_audit({"танк", "маг"}, {"маг", "лекарь"}, {"маг"}))
