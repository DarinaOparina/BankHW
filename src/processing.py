import re
from collections import Counter


def filter_by_state(data: list[dict[str, str | int]], state: str = "EXECUTED") -> list[dict[str, str | int]]:
    """Фильтрует список словарей по значению ключа 'state'."""
    return [item for item in data if item.get("state") == state]


def sort_by_date(data: list[dict[str, str | int]], is_sort_reverse: bool = True) -> list[dict[str, str | int]]:
    """Сортирует список словарей по ключу 'date'."""
    return sorted(data, key=lambda item: item.get("date", ""), reverse=is_sort_reverse)


def process_bank_search(data: list[dict], search: str) -> list[dict]:
    """Принимает список словарей с данными о банк. операциях и строку поиска,
    возвр-ет список словарей, где в описании есть такая строка"""
    pattern = re.compile(re.escape(search), re.IGNORECASE)
    result = []

    for operation in data:
        description = operation.get("description")
        if description and pattern.search(str(description)):
            result.append(operation)

    return result


def process_bank_operations(data: list[dict], categories: list) -> dict:
    """Принимет список словарей с данными о банковских оп-иях и список категорий,
    возвр-ет словарь с кол-вом операций в каждой ка-рии"""
    descriptions = [
        operation["description"]
        for operation in data
            if operation.get("description") in categories
    ]
    counts = Counter(descriptions)
    return {category: counts.get(category, 0) for category in categories}
