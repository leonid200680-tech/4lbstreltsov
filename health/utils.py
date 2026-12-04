import json
import uuid
from pathlib import Path

from django.conf import settings


def data_dir() -> Path:
    """Папка с JSON-файлами."""
    return Path(settings.DATA_DIR)


def safe_filename() -> str:
    """Генерируем имя сами — uuid4 + .json (имя пользователя игнорируется)."""
    return f"{uuid.uuid4().hex}.json"


def list_data_files() -> list[Path]:
    """Все JSON-файлы в папке данных."""
    return sorted(data_dir().glob('*.json'))


def save_record_as_file(record: dict) -> Path:
    """Сохраняет введённую через форму запись в новый JSON-файл."""
    payload = {'records': [record], 'count': 1}
    path = data_dir() / safe_filename()
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding='utf-8',
    )
    return path


def save_uploaded_file(raw: bytes) -> Path:
    """Сохраняет провалидированный загруженный файл под новым именем."""
    path = data_dir() / safe_filename()
    path.write_bytes(raw)
    return path


def delete_file(path: Path) -> None:
    """Удаляет файл с диска."""
    try:
        path.unlink()
    except FileNotFoundError:
        pass


def read_records(path: Path) -> list[dict]:
    """Читает records из одного файла."""
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        return data.get('records', [])
    except (json.JSONDecodeError, OSError):
        return []


def flatten_records(records: list[dict]) -> tuple[list[str], list[list]]:
    """Собирает объединение всех ключей и строки значений для таблицы."""
    keys = []
    for r in records:
        for k in r.keys():
            if k not in keys:
                keys.append(k)
    rows = [[r.get(k, '—') for k in keys] for r in records]
    return keys, rows