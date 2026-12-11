# === Stage 17: Избранное ===
# Project: CameraKit
class FavoriteMixin:
    """Добавляет поддержку избранного к сущности «предмет»."""

    def __init__(self, favorite=False, **kwargs):
        super().__init__(**kwargs)
        self.favorite = favorite

    def is_favorite(self):
        return self.favorite

    def set_favorite(self, value):
        if value not in (True, False):
            raise ValueError("Пометка должна быть True или False")
        self.favorite = value
        return self.favorite

    def toggle_favorite(self):
        self.set_favorite(not self.favorite)
        return self.favorite

    def favorite_status(self):
        return "в избранном" if self.favorite else "не в избранном"


def add_to_favorites(items, subject):
    """Добавляет предмет к списку избранных."""
    if subject not in items:
        raise KeyError("Предмет не найден")
    subject.set_favorite(True)
    return subject


def remove_from_favorites(items, subject):
    """Снимает пометку избранного с предмета."""
    if subject not in items:
        raise KeyError("Предмет не найден")
    subject.set_favorite(False)
    return subject


def list_favorites(items):
    """Возвращает список предметов, отмеченных как избранные."""
    return [item for item in items if item.is_favorite()]


def is_in_favorites(items, subject):
    """Проверяет, находится ли предмет в избранном."""
    return any(item is subject and item.is_favorite() for item in items)


def favorite_count(items):
    """Возвращает количество избранных предметов."""
    return len(list_favorites(items))
