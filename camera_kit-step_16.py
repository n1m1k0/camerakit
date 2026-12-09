# === Stage 16: Слияние записей ===
# Project: CameraKit
def merge_records(source, target, field_selector):
    """
    Объединяет две записи «предмет»: source и target.
    Для каждого поля выбор победителя определяется в словаре field_selector:
    'keep'    -> берётся значение из source
    'replace' -> берётся значение из target
    'merge'   -> значения из обеих записей объединяются в список (если не числа)
    'first'   -> берётся первое непустое значение (source, затем target)
    Возвращает новую запись-результат.
    """
    merged = {}
    for key in source.keys() | target.keys():
        sv = source.get(key)
        tv = target.get(key)
        kind = field_selector.get(key, 'first')
        if kind == 'keep':
            merged[key] = sv
        elif kind == 'replace':
            merged[key] = tv
        elif kind == 'merge':
            merged[key] = _merge_values(sv, tv)
        else:  # first
            merged[key] = _first_nonempty(sv, tv)
    return merged


def _merge_values(sv, tv):
    """Объединяет два значения в список для полей типа merge."""
    if sv is None:
        return tv
    if tv is None:
        return sv
    if isinstance(sv, (int, float)) and isinstance(tv, (int, float)):
        return tv
    return [sv, tv]


def _first_nonempty(sv, tv):
    """Возвращает первое непустое значение."""
    if sv is not None and sv != '':
        return sv
    if tv is not None and tv != '':
        return tv
    return None


if __name__ == '__main__':
    source = {
        'name': 'Canon EOS R5',
        'type': 'mirrorless',
        'serial': 'SN-1001',
        'purchase_date': '2021-05-10',
    }
    target = {
        'name': 'Canon EOS R5',
        'type': 'mirrorless',
        'serial': 'SN-1001',
        'purchase_date': '2021-05-15',
    }
    selector = {
        'name': 'keep',
        'type': 'first',
        'serial': 'replace',
        'purchase_date': 'merge',
    }
    print(merge_records(source, target, selector))
