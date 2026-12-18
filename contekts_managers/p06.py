import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


def prepare_database(db_path):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        con.execute("CREATE TABLE tickets (seat TEXT PRIMARY KEY, name TEXT NOT NULL)")
        con.execute("INSERT INTO tickets (seat, name) VALUES (?, ?)", ("A1", "Капитан"))
        con.commit()


def book_trip(db_path, bookings):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            con.executemany("INSERT INTO tickets (seat, name) VALUES (?, ?)", bookings)


def read_tickets(db_path):
    with closing(sqlite3.connect(db_path)) as con:
        return con.execute("SELECT seat, name FROM tickets ORDER BY seat").fetchall()


def check_booking(folder, bookings, expected, *, fails=False):
    with TemporaryDirectory(dir=folder) as directory:
        db_path = Path(directory) / "ship.db"
        prepare_database(db_path)
        try:
            book_trip(db_path, bookings)
        except sqlite3.IntegrityError as error:
            if not fails:
                raise
            print("Транзакция отменена:", error)
        else:
            assert not fails, "Ожидался IntegrityError."
        tickets = read_tickets(db_path)
        assert tickets == expected
        print("Билеты после проверки:", tickets)


if __name__ == "__main__":
    captain = [("A1", "Капитан")]
    group = [("A2", "Кот"), ("A3", "Робот")]
    with TemporaryDirectory() as directory:
        print("Примеры из задания:")
        check_booking(directory, group, captain + group)
        check_booking(directory, [("A2", "Кот"), ("A1", "Пират")], captain, fails=True)
