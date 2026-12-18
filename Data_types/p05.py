import unicodedata


def unique_nicknames(names: list[str]) -> list[str]:

    result = []
    seen = set()
    for nick in names:
        nick = nick.strip().casefold()
        norm_nick = unicodedata.normalize("NFC", nick)

        if not norm_nick:
            continue
        if norm_nick in seen:
            continue
        seen.add(norm_nick)
        result.append(norm_nick)
    return result

names = [" УТКА ", "утка", "И\u0306ожик", "ЙОЖИК", " ", "И\u0306\u0306ожик", "И\u0306\u0306\u0306\u0306\u0306\u0306\u0306\u0306ожик"]

print(unique_nicknames(names))
print(unique_nicknames(["Straße", "STRASSE"]))

print(unique_nicknames([]))

print(unique_nicknames(["  ", "\t\t", "\n"]))

print(unique_nicknames(["é", "e\u0301", "É"]))

print(unique_nicknames(["a", "а"]))