def meme_rating(votes: list[str]) -> list[tuple[str, int]]:
    counts = {}
    for mem in votes:
        try:
            counts[mem] += 1
        except KeyError:
            counts[mem] = 1

    pairs = list(counts.items())
    pairs.sort(key=lambda p: p[1], reverse=True)

    return pairs

print(meme_rating(["утка", "гусь", "кот", "утка", "кот"]))
print(meme_rating(["z", "a"]))
print(meme_rating([]))