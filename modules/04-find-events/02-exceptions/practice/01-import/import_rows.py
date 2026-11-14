"""Импорт строк с единым счётчиком отклонений."""
def prepare(row):
    quantity = int(row["quantity"])
    price = row["price"]
    return quantity * price


def main():
    rows = [{"id": 841, "quantity": "2", "price": 700},
            {"id": 842, "quantity": "many", "price": 300},
            {"id": 843, "quantity": "3", "unit_price": 400},
            {"id": 844, "quantity": "1", "price": 900}]
    totals = []
    rejected = 0
    for row in rows:
        try:
            amount = prepare(row)
        except (ValueError, KeyError):
            rejected = rejected + 1
        else:
            totals.append(amount)
    print("Импорт завершён")
    return totals, rejected


if __name__ == "__main__":
    main()
