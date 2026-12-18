import subprocess
import sys
from unittest.mock import patch


FAST = "print(42)"
BROKEN = "raise SystemExit(7)"
SLEEPY = "import time; time.sleep(30)"


def run_robot(code, timeout):
    command = [sys.executable, "-c", code]
    with subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    ) as proc:
        try:
            stdout, stderr = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.communicate()
            raise
        if proc.returncode != 0:
            raise subprocess.CalledProcessError(
                proc.returncode, command, output=stdout, stderr=stderr
            )
        return stdout


def check_cleanup(proc):
    assert proc.poll() is not None
    assert proc.stdout.closed and proc.stderr.closed


if __name__ == "__main__":
    started = []
    original_popen = subprocess.Popen

    def record_process(*args, **kwargs):
        proc = original_popen(*args, **kwargs)
        started.append(proc)
        return proc

    print("Примеры из задания:")
    with patch.object(subprocess, "Popen", side_effect=record_process):
        assert run_robot(FAST, timeout=3) == "42\n"
        check_cleanup(started[-1])
        print("Успех: получен '42\\n', процесс завершён.")

        try:
            run_robot(BROKEN, timeout=3)
        except subprocess.CalledProcessError as error:
            assert error.returncode == 7
            assert error.cmd == [sys.executable, "-c", BROKEN]
            assert error.output == error.stderr == ""
        else:
            raise AssertionError("Ожидался CalledProcessError.")
        check_cleanup(started[-1])
        print("Ошибка запускаемой программы: код 7, потоки закрыты.")

        try:
            run_robot(SLEEPY, timeout=0.2)
        except subprocess.TimeoutExpired as error:
            assert error.timeout == 0.2
        else:
            raise AssertionError("Ожидался TimeoutExpired.")
        check_cleanup(started[-1])
        print("Тайм-аут: процесс остановлен, потоки закрыты.")