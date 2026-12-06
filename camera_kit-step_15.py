# === Stage 15: Поиск дубликатов ===
# Project: CameraKit
import datetime


def normalize_name(value):
    text = value.strip() if isinstance(value, str) else str(value).strip()
    return text.lower().replace(" ", "").replace("-", "").replace("_", "")


def normalize_serial(value):
    text = str(value).strip()
    digits = "".join(ch for ch in text if ch.isdigit())
    return digits


def normalize_date(value):
    if not value:
        return ""
    if isinstance(value, datetime.datetime):
        return value.date().isoformat()
    if isinstance(value, datetime.date):
        return value.isoformat()
    text = str(value).strip()
    try:
        return datetime.datetime.fromisoformat(text).date().isoformat()
    except ValueError:
        return text


def duplicate_keys(items):
    normalized = [
        (normalize_name(item.get("name")),
         normalize_serial(item.get("serial")),
         normalize_date(item.get("purchase_date")))
        for item in items
    ]
    seen = {}
    for index, key in enumerate(normalized):
        if key in seen:
            yield index, seen[key]
        else:
            seen[key] = index
