# === Stage 22: Общая сводка ===
# Project: CameraKit
def summarize_items(records):
    """Формирует сводку по всем предметам: общее количество,
    распределение по типу и самые свежие записи для каждого типа.

    records: список словарей с ключами 'name', 'type', 'serial', 'bought'.
    Возвращает словарь со сводочными данными.
    """
    if not records:
        return {"total": 0, "by_type": {}, "latest_per_type": {}}

    from datetime import datetime

    by_type = {}
    latest_by_type = {}
    latest_record_by_type = {}

    for record in records:
        item_type = record.get("type", "unknown")
        bought = record.get("bought")
        bought_dt = None
        if bought:
            bought_dt = parse_bought_date(bought)

        by_type[item_type] = by_type.get(item_type, 0) + 1

        if bought_dt is None or latest_record_by_type.get(item_type) is None or \
                (bought_dt > latest_record_by_type[item_type]):
            latest_record_by_type[item_type] = record
            latest_by_type[item_type] = bought_dt

    summary = {"total": len(records), "by_type": by_type, "latest_per_type": latest_by_type}
    return summary


def parse_bought_date(value):
    """Преобразует строку даты покупки в datetime.

    Поддерживает форматы: 'YYYY-MM-DD', 'YYYY-MM-DD HH:MM:SS',
    'YYYY-MM-DD HH:MM', 'YYYY-MM-DDTHH:MM:SS'.
    """
    from datetime import datetime

    if isinstance(value, datetime):
        return value
    text = str(value).strip()
    if not text:
        return None
    formats = ["%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"]
    for fmt in formats:
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    return None


def format_latest_entries(summary):
    """Форматирует список самых свежих записей для вывода в консоль."""
    if not summary or not summary.get("latest_per_type"):
        return "Нет записей для сводки."

    lines = []
    for item_type, record in sorted(
        summary["latest_per_type"].items(),
        key=lambda kv: kv[1].get("bought") or datetime.min,
        reverse=True,
    ):
        bought = record.get("bought")
        if isinstance(bought, datetime):
            bought_str = bought.strftime("%Y-%m-%d %H:%M:%S")
        else:
            bought_str = str(bought)
        lines.append(
            f"[{item_type}] {record.get('name', 'unknown')} "
            f"(серия {record.get('serial', 'n/a')}) куплена {bought_str}"
        )
    return "\n".join(lines)
