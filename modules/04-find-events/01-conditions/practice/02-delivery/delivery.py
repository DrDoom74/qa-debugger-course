"""Назначение стоимости доставки после скидки."""
def main():
    orders = [{"id": 821, "method": "pickup", "amount": 3400, "discount": 700},
              {"id": 822, "method": "courier", "amount": 3200, "discount": 100},
              {"id": 823, "method": "courier", "amount": 3100, "discount": 400},
              {"id": 824, "method": "courier", "amount": 2500, "discount": 200}]
    invoices = []
    for order in orders:
        net = order["amount"] - order["discount"]
        if order["method"] == "pickup" or order["amount"] >= 3000:
            delivery = 0
        else:
            delivery = 250
        invoices.append({"id": order["id"], "delivery": delivery})  # OBSERVE
    print("Доставка назначена")
    return invoices


if __name__ == "__main__":
    main()
