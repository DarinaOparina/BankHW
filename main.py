from src.file_reader import read_csv_transactions, read_excel_transactions
from src.generators import filter_by_currency
from src.processing import filter_by_state, process_bank_search, sort_by_date
from src.utils import get_transactions
from src.widget import mask_account_card, get_data


def format_transaction(transaction: dict) -> str:
    """Форматирует транзакцию для вывода в консоль"""
    raw_date = transaction.get("date")
    date = get_data(raw_date) if raw_date else "Дата неизвестна"
    description = transaction.get("description") or ""

    from_raw = transaction.get("from")
    to_raw = transaction.get("to")

    from_info = mask_account_card(from_raw) if from_raw else ""
    to_info = mask_account_card(to_raw) if to_raw else ""

    if from_info and to_info:
        transfer_line = f"{from_info} -> {to_info}"
    else:
        transfer_line = to_info or from_info


    if "operationAmount" in transaction and isinstance(transaction["operationAmount"], dict):
        amount = transaction["operationAmount"].get("amount", "")
        currency = transaction["operationAmount"].get("currency", {}.get("name", ""))
    else:
        amount = transaction.get("amount", "")
        currency = transaction.get("currency_name") or transaction.get("currency_code") or ""

    return f"{date} {description}\n{transfer_line}\nСумма: {amount} {currency}"


def main() -> None:
    """Основная ф-ция"""
    print("Привет! Добро пожаловать в программу работы с банковскими транзакциями.")
    print("Выберите необходимый пункт меню:")
    print("1. Получить информацию о транзакциях из JSON-файла")
    print("2. Получить информацию о транзакциях из CSV-файла")
    print("3. Получить информацию о транзакциях из XLSX-файла")

    while True:
        choice = input("Пользователь: ").strip()
        if choice == "1":
            print("Для обработки выбран JSON-файл.")
            transactions = get_transactions("data/operations.json")
            break
        elif choice == "2":
            print("Для обработки выбран CSV-файл.")
            transactions = read_csv_transactions("data/transactions.csv")
            break
        elif choice == "3":
            print("Для обработки выбран XLSX-файл.")
            transactions = read_excel_transactions("data/transactions_excel.xlsx")
            break
        else:
            print("Некорректный ввод. Пожалуйста, выберите 1, 2 или 3.")

    valid_statuses = ("EXECUTED", "CANCELED", "PENDING")
    while True:
        print("\nВведите статус, по которому необходимо выполнить фильтрацию.")
        print("Доступные для фильтрации статусы: EXECUTED, CANCELED, PENDING")
        status = input("Пользователь: ").strip().upper()
        if status in valid_statuses:
            transactions = filter_by_state(transactions, status)
            print(f'Операция отфильтрована по статусу "{status}"')
            break
        else:
            print(f'Статус операции "{status}" недоступен.')

    sort_answer = input("\nОтсортировать операции по дате? Да/Нет\nПользователь: ").strip().lower()
    if sort_answer == "да":
        order_answer = input("Отсортировать по возрастанию или убыванию?\nПользователь: ").strip().lower()
        is_descending = "убыв" in order_answer
        transactions = sort_by_date(transactions, is_sort_reverse=is_descending)

    rub_answer = input("\nВыводить только рублевые транзакции? Да/Нет\nПользователь: ").strip().lower()
    if rub_answer == "да":
        transactions = list(filter_by_currency(transactions, "RUB"))

    search_answer = input("\nОтфильтровать список транзакций по определенному слову в описании? Да/Нет\nПользователь: ").strip().lower()
    if search_answer == "да":
        search_word = input("Введите слово для поиска: \nПользователь: ").strip()
        transactions = process_bank_search(transactions, search_word)

    print("\nРаспечатываю итоговый спикок транзакций...")
    if not transactions:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
    else:
        print(f'\nВсего банковских операций в выборке: {len(transactions)}\n')
        for transaction in transactions:
            print(format_transaction(transaction))
            print()


if __name__ == "__main__":
    main()
