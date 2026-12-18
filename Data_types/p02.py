# Так загружается здоровье в сломанной версии:
# hp = config.get("hp") or 100

def boss_settings(config: dict) -> dict:
    hp = config.get("hp")
    if hp is None:
        hp = 100

    nickname = config.get("nickname")
    if nickname is None:
        nickname = "Гоблин"

    friendly_fire = config.get("friendly_fire")
    if friendly_fire is None:
        friendly_fire = True

    settings = {"hp": hp, "nickname": nickname, "friendly_fire": friendly_fire}
    return settings

boss = ({"hp": None, "debug": 42})

new_settings = boss_settings(boss)
print(new_settings)