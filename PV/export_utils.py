import csv
import os
from pathlib import Path
from datetime import datetime


def get_default_export_dir():
    """
    Возвращает путь к папке «Документы» пользователя.
    На Windows: C:\\Users\\<User>\\Documents
    На Linux/macOS: ~/Documents (или ~, если Documents нет).
    """
    home = Path.home()
    docs = home / 'Documents'
    if docs.exists() and docs.is_dir():
        return docs
    # На Linux часто используется локализованное имя или просто ~
    return home


def resolve_export_path(filename, custom_dir=None):
    """
    Определяет итоговый путь файла.
    Если custom_dir передан и существует — используем его.
    Иначе — папка «Документы».
    """
    if custom_dir:
        base = Path(custom_dir)
    else:
        base = get_default_export_dir()

    # Если пользователь не передал расширение — добавим .csv
    if not filename.lower().endswith('.csv'):
        filename += '.csv'

    return base / filename


def export_rows_to_csv(headers, rows, filename, custom_dir=None):
    """
    Сохраняет строки в CSV (UTF-8 с BOM, чтобы Excel корректно открывал кириллицу).

    :param headers: список заголовков
    :param rows: список списков значений
    :param filename: имя файла (без пути)
    :param custom_dir: необязательная папка (строка или Path)
    :return: (path, error_message)
        path — Path к сохранённому файлу (или None при ошибке)
        error_message — текст ошибки для пользователя (или None)
    """
    path = resolve_export_path(filename, custom_dir)

    try:
        # Создаём папку, если её нет (только если передан custom_dir)
        if custom_dir:
            path.parent.mkdir(parents=True, exist_ok=True)

        # Открываем файл. errors='replace' — чтобы не падать на редких символах
        with open(path, mode='w', encoding='utf-8-sig', newline='') as f:
            writer = csv.writer(f, delimiter=';')
            writer.writerow(headers)
            for row in rows:
                writer.writerow(row)

        return path, None

    except PermissionError:
        return None, (
            f"Нет доступа для записи в файл «{path.name}». "
            f"Возможно, файл открыт в другой программе (Excel, Word) "
            f"или у вас недостаточно прав. Закройте файл и попробуйте снова."
        )
    except OSError as e:
        # OSError покрывает IOException, FileNotFoundError, диск переполнен и т.п.
        return None, (
            f"Не удалось сохранить файл «{path.name}»: {e.strerror or e}. "
            f"Проверьте путь и свободное место на диске."
        )
    except Exception as e:
        return None, f"Неожиданная ошибка при экспорте: {e}"


def make_export_filename(prefix):
    """Формирует имя файла с датой и временем, например: partners_2026-12-14_15-30.csv"""
    stamp = datetime.now().strftime('%Y-%m-%d_%H-%M')
    return f"{prefix}_{stamp}.csv"