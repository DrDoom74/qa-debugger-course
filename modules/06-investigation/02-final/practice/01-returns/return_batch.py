"""Обработка заявок на возврат товара."""
def read_quantity(row):
    quantity = int(row["requested"])  # CONVERT
    return quantity


def refund_amount(unit_price, quantity):
    amount = unit_price * quantity
    return amount  # AMOUNT


def process_return(row):
    quantity = read_quantity(row)
    remaining = row["sold"] - sum(row["returned_before"])
    allowed = quantity <= row["sold"]  # DECIDE
    amount = 0
    if allowed:  # BRANCH
        amount = refund_amount(row["unit_price"], quantity)
    return allowed, amount  # DECISION


def main():
    rows = [
        {"id": 1001, "sold": 5, "returned_before": [1], "requested": "2", "unit_price": 600, "unit_discount": 100},
        {"id": 1002, "sold": 4, "returned_before": [1, 2], "requested": "2", "unit_price": 800, "unit_discount": 0},
        {"id": 1003, "sold": 3, "returned_before": [], "requested": "three", "unit_price": 500, "unit_discount": 0},
        {"id": 1004, "sold": 6, "returned_before": [2], "requested": "4", "unit_price": 450, "unit_discount": 50},
        {"id": 1005, "sold": 2, "returned_before": [2], "requested": "1", "unit_price": 700, "unit_discount": 0},
        {"id": 1006, "sold": 5, "returned_before": [1], "requested": "5", "unit_price": 300, "unit_discount": 20},
    ]
    accepted = []
    rejected = []
    total_refund = 0
    for row in rows:
        try:
            allowed, amount = process_return(row)
        except ValueError:
            rejected.append(row["id"])
        else:
            if allowed:
                accepted.append({"id": row["id"], "amount": amount})
                total_refund = total_refund + amount
            else:
                rejected.append(row["id"])
        last_id = row["id"]  # RECORD
    print("Обработка завершена")  # RESULT
    return accepted, rejected, total_refund


if __name__ == "__main__":
    main()
