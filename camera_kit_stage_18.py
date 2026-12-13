# === Stage 18: Статусы записей ===
# Project: CameraKit
import enum


class ItemLifeStatus(str, enum.Enum):
    """Статусы жизненного цикла предмета."""

    ACQUIRED = "acquired"
    ACTIVE = "active"
    IN_REPAIR = "in_repair"
    SOLD = "sold"
    DISPOSED = "disposed"

    @classmethod
    def display_label(cls, status) -> str:
        return status.value.capitalize()


class ItemLifeTransitions(enum.Enum):
    """Допустимые переходы между статусами жизненного цикла предмета."""

    ACQUIRED_TO_ACTIVE = (ItemLifeStatus.ACQUIRED, ItemLifeStatus.ACTIVE)
    ACQUIRED_TO_IN_REPAIR = (ItemLifeStatus.ACQUIRED, ItemLifeStatus.IN_REPAIR)
    ACTIVE_TO_IN_REPAIR = (ItemLifeStatus.ACTIVE, ItemLifeStatus.IN_REPAIR)
    IN_REPAIR_TO_ACTIVE = (ItemLifeStatus.IN_REPAIR, ItemLifeStatus.ACTIVE)
    IN_REPAIR_TO_DISPOSED = (ItemLifeStatus.IN_REPAIR, ItemLifeStatus.DISPOSED)
    ACTIVE_TO_SOLD = (ItemLifeStatus.ACTIVE, ItemLifeStatus.SOLD)
    IN_REPAIR_TO_SOLD = (ItemLifeStatus.IN_REPAIR, ItemLifeStatus.SOLD)
    SOLD_TO_DISPOSED = (ItemLifeStatus.SOLD, ItemLifeStatus.DISPOSED)
    ACTIVE_TO_DISPOSED = (ItemLifeStatus.ACTIVE, ItemLifeStatus.DISPOSED)


def is_valid_transition(from_status: ItemLifeStatus, to_status: ItemLifeStatus) -> bool:
    for transition in ItemLifeTransitions:
        if transition.value[0] == from_status and transition.value[1] == to_status:
            return True
    return False


def apply_transition(item_status: ItemLifeStatus, new_status: ItemLifeStatus) -> ItemLifeStatus:
    if item_status == new_status:
        raise ValueError("Новый статус совпадает с текущим")
    if not is_valid_transition(item_status, new_status):
        raise ValueError(
            f"Недопустимый переход: {ItemLifeStatus.display_label(item_status)} "
            f"-> {ItemLifeStatus.display_label(new_status)}"
        )
    return new_status
