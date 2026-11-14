"""Подготовка сумм заказов для отчёта."""
def main():
    orders = [{"id": 871, "amount": 1800, "discount": 100},
              {"id": 872, "amount": 2400, "discount": 300},
              {"id": 873, "amount": 1600, "discount": 200}]
    report = []
    for order in orders:
        net = order["amount"] - order["discount"]
        if order["id"] == 872:
            net = net - order["discount"]
        report.append({"id": order["id"], "net": net})  # TRACE
    print("Отчёт подготовлен")
    return report


if __name__ == "__main__":
    main()
