class Dungeon:
    def __init__(self, rooms):
        self.rooms = tuple(rooms)

    def __iter__(self):
        return DungeonIterator(self.rooms)

class DungeonIterator:
    def __init__(self, rooms):
        self.rooms = rooms
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.rooms):
            raise StopIteration

        room = self.rooms[self.position]
        self.position += 1
        return room

dungeon = Dungeon(["скелет", "сундук", "выход"])
a, b = iter(dungeon), iter(dungeon)

print(next(a))  # "скелет"
print(next(a))  # "сундук"
print(next(b))  # "скелет"
print(list(a))  # ["выход"]
print(list(b))  # ["сундук", "выход"]
print(iter(a) is a)  # True

d = Dungeon([])
print(list(d))  # []

rooms = ["A", "B"]
d = Dungeon(rooms)
rooms.append("C")
print(list(d))  # ["A", "B"]