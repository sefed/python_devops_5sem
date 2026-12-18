import stat
from pathlib import Path


def rename_batch(root, apply=False):
    root = Path(root)
    plan = []
    for path in sorted(root.iterdir(), key=lambda item: item.name):
        if path.suffix.lower() != ".song" or path.name.startswith("birds-"):
            continue
        if stat.S_ISREG(path.lstat().st_mode):
            plan.append((path.name, f"birds-{path.name}"))

    for _, new_name in plan:
        target = root / new_name
        try:
            target.lstat()
        except FileNotFoundError:
            continue
        raise FileExistsError(f"Назначение уже занято: {target}")

    if apply:
        for old_name, new_name in plan:
            (root / old_name).rename(root / new_name)

    return plan

if __name__ == "__main__":
    from shutil import copytree
    from tempfile import mkdtemp

    data = Path(__file__).resolve().parent / "data" / "04"
    run = Path(mkdtemp(prefix="run-", dir=data))
    root = run / "in"
    copytree(data / "in", root)
    print(rename_batch(root)[0])
    rename_batch(root, apply=True)
    print(rename_batch(root))
