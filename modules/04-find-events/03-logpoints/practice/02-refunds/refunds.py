"""Проверка возвратов для отдельных заказов."""
def main():
    orders = [{"id": 881, "paid": 3000, "refunds": [500, 700], "requested": 800},
              {"id": 882, "paid": 2500, "refunds": [1000, 600], "requested": 900},
              {"id": 883, "paid": 4000, "refunds": [1700, 800], "requested": 1800},
              {"id": 884, "paid": 2000, "refunds": [600, 500], "requested": 1200}]
    approved = []
    for order in orders:
        allowed = order["requested"] <= order["paid"]
        approved.append({"id": order["id"], "allowed": allowed})  # AUDIT
    print("Проверка завершена")
    return approved


if __name__ == "__main__":
    main()
