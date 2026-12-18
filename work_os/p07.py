import subprocess


def ask(cmd, text, timeout=2):
    result = subprocess.run(
        cmd,
        input=text.encode("utf-8"),
        capture_output=True,
        shell=False,
        timeout=timeout,
    )
    if result.returncode != 0:
        message = result.stderr.decode("utf-8").strip()
        raise RuntimeError(message or f"код {result.returncode}")

    return result.stdout.decode("utf-8").rstrip("\r\n")


if __name__ == "__main__":
    import sys

    py = [sys.executable, "-c"]
    cmd = py + ["import sys; print(sys.stdin.read().upper())"]
    print(repr(ask(cmd, "birds")))

    try:
        ask(py + ["raise SystemExit(3)"], "")
    except RuntimeError as error:
        print(repr(error))
