from pathlib import PurePosixPath


def sidecars(path):
    source = PurePosixPath(path)
    text_path = source.with_suffix(".txt")
    birds_path = source.with_name(f"{source.stem}_birds.json")
    return str(text_path), str(birds_path)


if __name__ == "__main__":
    print(sidecars("sites/birds.v2.song"))
