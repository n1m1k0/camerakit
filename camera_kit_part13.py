# === Stage 13: Постраничный вывод ===
# Project: CameraKit
import math


def page_count(total, per_page):
    if per_page <= 0:
        return 0
    return math.ceil(total / per_page)


def paginate(items, page, per_page):
    if per_page <= 0:
        raise ValueError("per_page должен быть положительным")
    if page <= 0:
        return [], 0
    total = len(items)
    total_pages = page_count(total, per_page)
    if page > total_pages:
        return [], 0
    start = (page - 1) * per_page
    end = start + per_page
    return items[start:end], total
