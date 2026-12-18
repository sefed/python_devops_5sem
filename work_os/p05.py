import os


def child_env(label):
    label = label.strip()
    if not label:
        raise ValueError("Пустая метка задания")

    env = os.environ.copy()
    env["BIRDS_JOB"] = label
    env.pop("BIRDS_DRAFT", None)
    return env


if __name__ == "__main__":
    from unittest.mock import patch

    with patch.dict(os.environ, {"BIRDS_DRAFT": "1"}):
        env = child_env("  night  ")
        print(repr(env["BIRDS_JOB"]))
        print("BIRDS_DRAFT" in env)
        print(repr(os.environ["BIRDS_DRAFT"]))
