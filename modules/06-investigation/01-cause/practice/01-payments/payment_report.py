"""Отчёт о сумме завершённых платежей."""
def included(payment):
    result = payment["status"] != "cancelled"
    return result  # DECISION


def main():
    payments = [{"id": 111, "status": "paid", "amount": 900},
                {"id": 112, "status": "pending", "amount": 600},
                {"id": 113, "status": "paid", "amount": 700},
                {"id": 114, "status": "cancelled", "amount": 400}]
    total = 0
    for payment in payments:
        if included(payment):
            total = total + payment["amount"]  # ADD
    print("Отчёт подготовлен")  # RESULT
    return total


if __name__ == "__main__":
    main()
