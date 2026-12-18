from pathlib import Path
from tempfile import TemporaryDirectory


def count_coins(path):
    with open(path, encoding="utf-8") as file:
        total = 0
        for line in file:
            text = line.strip()
            if text:
                total += int(text)
        return total


def show_coin_count(path):
    filename = Path(path).name
    try:
        total = count_coins(path)
    except FileNotFoundError:
        print(f"Файл {filename} не найден.")
    except ValueError:
        print(f"В файле {filename} на каждой непустой строке должно быть целое число.")
    else:
        print(f"Сумма в файле {filename}: {total}")


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        folder = Path(directory)
        coins = folder / "coins.txt"
        empty = folder / "empty.txt"
        invalid = folder / "invalid.txt"
        coins.write_text("120\n80\n\n50\n", encoding="utf-8")
        empty.write_text("", encoding="utf-8")
        invalid.write_text("120\nпотом посчитаю\n\n50\n", encoding="utf-8")

        print("Примеры из задания:")
        assert count_coins(coins) == 250
        assert count_coins(empty) == 0
        for path in (coins, empty, invalid, folder / "missing.txt"):
            show_coin_count(path)

        print("\nДва опыта с закрытием файла:")
        with open(coins, encoding="utf-8") as file:
            file.readline()
        assert file.closed
        print(f"После обычного выхода: file.closed = {file.closed}")

        try:
            with open(coins, encoding="utf-8") as file:
                int("ой")
        except ValueError:
            assert file.closed
            print(f"После ошибки int('ой'): file.closed = {file.closed}")
