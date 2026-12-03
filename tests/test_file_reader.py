from unittest.mock import patch
import pandas as pd

from src.file_reader import read_csv_transactions, read_excel_transactions


@patch("src.file_reader.pd.read_csv")
def test_read_csv_transactions(mock_read_csv: patch) -> None:
    mock_read_csv.return_value = pd.DataFrame([{"id": 676767, "state": "Executed", "amount": 99977}])
    result = read_csv_transactions("data/transactions.csv")
    assert result == [{"id": 676767, "state": "Executed", "amount": 99977}]
    mock_read_csv.assert_called_once_with("data/transactions.csv", delimiter=";")


@patch("src.file_reader.pd.read_csv", side_effect=FileNotFoundError)
def test_read_csv_transactions_error(mock_read_csv: patch) -> None:
    result = read_csv_transactions("non_existent.csv")
    assert result == []


@patch("src.file_reader.pd.read_excel")
def test_read_excel_transactions(mock_read_excel: patch) -> None:
    mock_read_excel.return_value = pd.DataFrame([{"id": 7779996, "state": "EXECUTED", "amount": 99977}])
    result = read_excel_transactions("data/transactions_excel.xlsx")
    assert result == [{"id": 7779996, "state": "EXECUTED", "amount": 99977}]
    mock_read_excel.assert_called_once_with("data/transactions_excel.xlsx")


@patch("src.file_reader.pd.read_excel", side_effect=FileNotFoundError)
def test_read_excel_transactions_error(mock_read_excel: patch) -> None:
    result = read_excel_transactions("non_existent.xlsx")
    assert result == []
