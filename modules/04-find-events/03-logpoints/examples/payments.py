"""Начисление оплаченных заказов."""
def main():
    orders = [{"id": 861, "amount": 1000, "discount": 100},
              {"id": 862, "amount": 1500, "discount": 200},
              {"id": 863, "amount": 800, "discount": 0}]
    revenue = 0
    for order in orders:
        net = order["amount"] - order["discount"]
        revenue = revenue + net  # ADD
        last_id = order["id"]  # TRACE
    print("Начисление завершено")
    return revenue


if __name__ == "__main__":
    main()
