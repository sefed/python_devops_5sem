class CryMeta(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        cry = namespace.get("battle_cry")
        if namespace.get("abstract") is not True:
            if not isinstance(cry, str) or not cry.strip():
                raise TypeError(
                    f"Класс {name} обязан объявить battle_cry — непустую строку"
                )
        return super().__new__(mcls, name, bases, namespace, **kwargs)


class Boss(metaclass=CryMeta):
    abstract = True


class Dragon(Boss):
    battle_cry = "Верните мои дедлайны!"


assert type(Boss) is CryMeta
assert type(Dragon) is CryMeta
assert type(Dragon()) is Dragon
assert Boss.abstract is True
assert not hasattr(Boss, "battle_cry")
assert Dragon.battle_cry == "Верните мои дедлайны!"


try:
    class Silent(Dragon):
        pass
    raise AssertionError("Ожидали TypeError для Silent")
except TypeError:
    pass


try:
    class Ghost(Boss):
        battle_cry = "   "
    raise AssertionError("Ожидали TypeError для Ghost")
except TypeError:
    pass


try:
    class Robot(Boss):
        battle_cry = 42
    raise AssertionError("Ожидали TypeError для Robot")
except TypeError:
    pass


class Abstract2(Boss):
    abstract = True


try:
    class Sneaky(Boss):
        abstract = 1
    raise AssertionError("Ожидали TypeError для Sneaky")
except TypeError:
    pass


try:
    class SilentAbstract(Boss):
        pass
    raise AssertionError("Ожидали TypeError для SilentAbstract")
except TypeError:
    pass


class Trimmed(Boss):
    battle_cry = "  Гррр!  "

assert Trimmed.battle_cry == "  Гррр!  "