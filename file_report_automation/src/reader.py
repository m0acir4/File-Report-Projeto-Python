import csv
from pathlib import Path
from src.exceptions import FileReadError


def read_csv(file_path: Path) -> list[dict]:
    if not file_path.exists():
        raise FileReadError(f"Arquivo não encontrado: {file_path}")

    try:
        with open(file_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)
    except Exception as e:
        raise FileReadError(f"Erro ao ler arquivo: {e}")
