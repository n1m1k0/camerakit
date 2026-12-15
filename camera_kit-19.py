# === Stage 19: Смена статуса ===
# Project: CameraKit
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class ItemStatus(str, Enum):
    OWNED = "owned"
    SELLING = "selling"
    SOLD = "sold"
    BROKEN = "broken"
    DISPOSED = "disposed"


# Допустимые переходы между статусами.
# Ключ - текущий статус, значение - список разрешённых следующих статусов.
TRANSITIONS: dict[ItemStatus, tuple[ItemStatus, ...]] = {
    ItemStatus.OWNED: (ItemStatus.SELLING, ItemStatus.BROKEN, ItemStatus.DISPOSED),
    ItemStatus.SELLING: (ItemStatus.OWNED, ItemStatus.SOLD, ItemStatus.DISPOSED),
    ItemStatus.SOLD: (ItemStatus.OWNED),
    ItemStatus.BROKEN: (ItemStatus.OWNED, ItemStatus.SOLD, ItemStatus.DISPOSED),
    ItemStatus.DISPOSED: (),
}


@dataclass
class StatusChange:
    """Запись о смене статуса предмета."""
    item_name: str
    from_status: ItemStatus
    to_status: ItemStatus
    reason: str
    changed_at: datetime = field(default_factory=datetime.now)


class StatusRegistry:
    """Регистр смен статуса предметов с проверкой допустимых переходов."""

    def __init__(self) -> None:
        self._changes: list[StatusChange] = []

    def change_status(
        self,
        item_name: str,
        from_status: ItemStatus,
        to_status: ItemStatus,
        reason: str,
    ) -> StatusChange:
        """Проверить допустимость перехода и записать смену статуса.

        Возвращает объект StatusChange.
        """
        if from_status not in TRANSITIONS:
            raise ValueError(f"Неизвестный статус: {from_status}")
        if to_status not in TRANSITIONS[from_status]:
            raise ValueError(
                f"Недопустимый переход из статуса {from_status} в {to_status}"
            )
        if not reason or not reason.strip():
            raise ValueError("Причина смены статуса обязательна")

        change = StatusChange(
            item_name=item_name,
            from_status=from_status,
            to_status=to_status,
            reason=reason.strip(),
            changed_at=datetime.now(),
        )
        self._changes.append(change)
        return change

    def get_changes(self, item_name: Optional[str] = None) -> list[StatusChange]:
        """Получить список записей о сменах статуса."""
        if item_name is None:
            return list(self._changes)
        return [c for c in self._changes if c.item_name == item_name]
