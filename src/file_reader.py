from typing import Any
import pandas as pd


def read_csv_transactions(file_path: str) -> list[dict[Any, Any]]:
    """
    Считывает фин. операции из CSV-файла
    и возвращает список словарей
    """
    try:
        df = pd.read_csv(file_path, delimiter=";")
        df = df.where(pd.notnull(df), None)
        return df.to_dict(orient="records")
    except Exception:
        return []


def read_excel_transactions(file_path: str) -> list[dict[Any, Any]]:
    """
    Считывает фин. операции из excel- файла
    и возвращает список словарей
    """
    try:
        df = pd.read_excel(file_path)
        df = df.where(pd.notnull(df), None)
        return df.to_dict(orient="records")
    except Exception:
        return []
