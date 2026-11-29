# === Stage 12: Группировка ===
# Project: CameraKit
from collections import Counter


def group_by_type(items):
    counts = Counter(item['тип'] for item in items)
    return dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))


def summarize(items):
    total = len(items)
    counts = group_by_type(items)
    return {
        'всего': total,
        'по типам': counts,
    }


if __name__ == '__main__':
    data = [
        {'название': 'Sony A7III', 'тип': 'беззеркалка', 'серийный_номер': 'SN1001', 'дата_покупки': '2022-05-10'},
        {'название': 'Canon 5D', 'тип': 'зеркалка', 'серийный_номер': 'SN2002', 'дата_покупки': '2021-11-03'},
        {'название': 'Nikon Z5', 'тип': 'беззеркалка', 'серийный_номер': 'SN3003', 'дата_покупки': '2023-01-20'},
        {'название': 'Fuji X-T30', 'тип': 'беззеркалка', 'серийный_номер': 'SN4004', 'дата_покупки': '2022-08-15'},
        {'название': 'Canon EF 50mm', 'тип': 'объектив', 'серийный_номер': 'SL1001', 'дата_покупки': '2022-09-01'},
    ]

    result = summarize(data)
    print(f"Всего предметов: {result['всего']}")
    print("По группам:")
    for тип, количество in result['по типам'].items():
        print(f"  {тип}: {количество}")
