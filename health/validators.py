import json


class ValidationError(Exception):
    """Ошибка валидации загружаемого JSON-файла."""
    pass


# Обязательные поля каждой записи — по формату данных из ТЗ
REQUIRED_FIELDS = {
    'full_name': str,
    'age': int,
    'gender': str,
    'blood_pressure': str,
    'heart_rate': int,
    'temperature': (int, float),
    'diagnosis': str,
    'examination_date': str,
    'notes': str,
}


def validate_json_bytes(raw: bytes) -> dict:
    """Проверяет структуру JSON-файла перед сохранением на диск."""
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        raise ValidationError('Файл не является текстом в кодировке UTF-8.')

    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValidationError(f'Некорректный JSON: {e}')

    if not isinstance(data, dict):
        raise ValidationError('Корень JSON должен быть объектом.')

    if 'records' not in data or not isinstance(data['records'], list):
        raise ValidationError('Отсутствует обязательный список "records".')

    for i, rec in enumerate(data['records']):
        if not isinstance(rec, dict):
            raise ValidationError(f'Элемент records[{i}] не является объектом.')
        for field, ftype in REQUIRED_FIELDS.items():
            if field not in rec:
                raise ValidationError(f'В records[{i}] нет поля "{field}".')
            if not isinstance(rec[field], ftype):
                raise ValidationError(f'В records[{i}] поле "{field}" имеет неверный тип.')

    if 'count' in data and data['count'] != len(data['records']):
        raise ValidationError('Поле "count" не совпадает с длиной "records".')

    return data