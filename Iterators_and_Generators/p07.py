from contextlib import closing

def clean_lines(path):
    with open(path, encoding="utf-8") as source:
        for line in source:
            stripped = line.strip()
            if stripped:
                yield stripped

def first_line(path):
    lines = clean_lines(path)
    try:
        for line in lines:
            return line
        return None
    finally:
        lines.close()


print(list(clean_lines("clues.txt")))

print(first_line("clues.txt"))


print(first_line("empty.txt"))


print(list(clean_lines("spaces.txt")))


print(first_line("spaces.txt"))


print(list(clean_lines("no_newline.txt")))