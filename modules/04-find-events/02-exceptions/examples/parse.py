"""Импорт количества товара с учётом некорректных строк."""
def read_quantity(row):
    quantity = int(row["quantity"])  # CONVERT
    return quantity


def main():
    rows = [{"id": 831, "quantity": "4"},
            {"id": 832, "quantity": "four"},
            {"id": 833, "quantity": "7"}]
    accepted = []
    rejected = 0
    for row in rows:
        try:
            quantity = read_quantity(row)
        except ValueError:
            rejected = rejected + 1
        else:
            accepted.append({"id": row["id"], "quantity": quantity})
    print("Импорт завершён")
    return accepted, rejected


if __name__ == "__main__":
    main()
