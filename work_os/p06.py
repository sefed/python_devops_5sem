import shutil
from pathlib import Path, PurePosixPath
from zipfile import ZipFile


def unpack_top(archive, dst):
    dst = Path(dst)
    extracted = []

    with ZipFile(archive) as parcel:
        dst.mkdir(parents=True, exist_ok=True)
        if any(dst.iterdir()):
            raise FileExistsError(f"Папка назначения не пуста: {dst}")

        for entry in parcel.infolist():
            path = PurePosixPath(entry.filename)
            if entry.is_dir() or len(path.parts) != 1 or path.suffix.lower() != ".song":
                continue

            with parcel.open(entry) as source, (dst / path.name).open("xb") as target:  #xb создание нового файла и запись байтов
                shutil.copyfileobj(source, target)
            extracted.append(path.name)

    return sorted(extracted)

if __name__ == "__main__":
    from tempfile import mkdtemp

    data = Path(__file__).resolve().parent / "data" / "06"
    run = Path(mkdtemp(prefix="run-", dir=data))
    print(unpack_top(data / "parcel.zip", run / "out"))
