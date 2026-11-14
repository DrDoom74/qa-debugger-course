"""Расчёт доставки по сумме заказа после скидки."""
def main():
    subtotal = 3400
    discount = 500
    net = subtotal - discount
    free_from = 3000
    if net >= free_from:  # DECIDE
        delivery = 0
    else:
        delivery = 250
    total = net + delivery
    print("Расчёт завершён")  # RESULT
    return total


if __name__ == "__main__":
    main()
