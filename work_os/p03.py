def longest_run(path):
    length = start = 0
    best_length = best_start = 0

    with open(path, encoding="utf-8") as journal:
        for number, line in enumerate(journal, start=1):
            event = line.strip()
            if not event or event.startswith("#"):
                continue
            if event == "STOP":
                length = 0
                continue
            if event != "BIRD":
                raise ValueError(f"строка {number}")

            if length == 0:
                start = number
            length += 1
            if length > best_length:
                best_length, best_start = length, start

    return best_length, best_start

if __name__ == "__main__":
    from pathlib import Path

    data = Path(__file__).resolve().parent / "data" / "03"
    print(longest_run(data / "events.txt"))
