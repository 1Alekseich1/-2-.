"""Генерирует локальные данные доступа без перезаписи существующего .env."""
from pathlib import Path
from secrets import token_hex

base = Path(__file__).resolve().parent
lines = (base / ".env.example").read_text().splitlines()
with (base / ".env").open("x", encoding="utf8") as out:
    for line in lines:
        print(line + ("a1"+token_hex(24) if line.endswith("=") else ""), file=out)
