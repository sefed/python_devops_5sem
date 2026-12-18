
def minefield(rows, cols, mines) -> list[list[str]]:
    result = [["."] * cols for _ in range(rows)]
    for r, c in mines:
        result[r][c] = "*"
    return result

print(minefield(2, 3, [(0, 1)]))
print(minefield(0, 3, [])) # []
print(minefield(2, 0, [])) # [[], []]

print(minefield(3, 3, [(0, 0), (1, 1), (2, 2)]))

print(minefield(2, 2, [(0, 0), (0, 0)]))  # повтор
