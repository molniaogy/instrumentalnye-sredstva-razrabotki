"""Запускает три проверки и сохраняет их фактический вывод."""

import os
from pathlib import Path
import platform
import subprocess
import sys


def main():
    folder = Path(__file__).resolve().parent
    log_path = folder.parent / "test_results.txt"
    environment = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    checks = [
        ("check_product.py",),
        ("-m", "pytest", "-v"),
        ("-m", "pytest", "-v", "-m", "not slow"),
    ]
    failed = False
    with log_path.open("w", encoding="utf-8") as log:
        print(f"ОС: {platform.platform()}\nPython: {sys.version.split()[0]}", file=log)
        for arguments in checks:
            command = [sys.executable, *arguments]
            result = subprocess.run(
                command,
                cwd=folder,
                env=environment,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                encoding="utf-8",
                errors="replace",
            )
            block = f"\n> {subprocess.list2cmdline(command)}\n{result.stdout.rstrip()}\n"
            print(block, end="")
            log.write(block)
            failed |= result.returncode != 0
    print(f"Вывод сохранён в {log_path}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
