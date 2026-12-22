# === Stage 21: Просмотр истории ===
# Project: CameraKit
def format_subject_history(subject):
    """Форматирует историю одной записи «предмет» в компактном виде."""
    try:
        name = subject.name
    except AttributeError:
        name = getattr(subject, "title", "предмет")
    try:
        serial = subject.serial_number
    except AttributeError:
        serial = getattr(subject, "serial", "без серийного номера")
    try:
        purchase_date = subject.purchase_date
    except AttributeError:
        purchase_date = getattr(subject, "purchased_on", "дата неизвестна")
    if isinstance(purchase_date, str):
        purchase_date = purchase_date[:10] if len(purchase_date) >= 10 else purchase_date
    return f"{name} | #{serial} | куплено: {purchase_date}"


def print_subject_history(records, subject_id):
    """Показывает историю записи «предмет» по идентификатору."""
    for record in records:
        if getattr(record, "id", None) == subject_id:
            print(format_subject_history(record))
            return
    print("Предмет не найден")


def summarize_shots(shots):
    """Компактное резюме съёмок для предмета."""
    if not shots:
        return "съёмок: 0"
    total = len(shots)
    by_location = {}
    for shot in shots:
        location = getattr(shot, "location", "без места")
        by_location[location] = by_location.get(location, 0) + 1
    detail = " | ".join(f"{loc}={cnt}" for loc, cnt in sorted(by_location.items()))
    return f"съёмок: {total} | {detail}"


def full_history_line(subject, shots=None):
    """Собирает одну строку истории предмета с учётом съёмок."""
    base = format_subject_history(subject)
    summary = summarize_shots(shots) if shots else "съёмок: 0"
    return f"{base} | {summary}"
