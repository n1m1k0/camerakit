# === Stage 20: История изменений ===
# Project: CameraKit
import datetime


class ChangeRecord:
    """Одна запись из истории изменений предмета."""

    def __init__(self, description, changed_at=None, changed_by=None):
        self.description = description
        self.changed_at = changed_at or datetime.datetime.now().isoformat(timespec="seconds")
        self.changed_by = changed_by


class ChangeLog:
    """Хранит хронологическую историю изменений для одного предмета.

    Записи добавляются в конец списка (новые — ниже), поэтому чтение
    снизу вверх даёт естественную последовательность «от старого к новому».
    """

    def __init__(self):
        self._records = []

    def add(self, description, changed_by=None):
        record = ChangeRecord(description, changed_by=changed_by)
        self._records.append(record)
        return record

    def snapshot(self):
        """Возвращает копию списка записей для безопасной передачи."""
        return list(self._records)

    def clear(self):
        self._records.clear()

    def __len__(self):
        return len(self._records)

    def __repr__(self):
        return f"ChangeLog(records={len(self._records)})"
