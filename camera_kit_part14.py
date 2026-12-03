# === Stage 14: Быстрые фильтры ===
# Project: CameraKit
from datetime import date, timedelta


class Subject:
    def __init__(self, name, kind, serial_number, purchase_date):
        self.name = name
        self.kind = kind
        self.serial_number = serial_number
        self.purchase_date = purchase_date

    def is_overdue(self):
        return self.purchase_date < date.today()

    def is_this_week(self):
        today = date.today()
        start = today - timedelta(days=today.weekday())
        return start <= self.purchase_date <= today

    def is_today(self):
        return self.purchase_date == date.today()


def filter_today(projects):
    return [
        project
        for project in projects
        if project.purchase_date == date.today()
    ]


def filter_this_week(projects):
    today = date.today()
    start = today - timedelta(days=today.weekday())
    return [
        project
        for project in projects
        if start <= project.purchase_date <= today
    ]


def filter_overdue(projects):
    return [
        project
        for project in projects
        if project.purchase_date < date.today()
    ]
