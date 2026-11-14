"""Применение скидки и расчёт платы за упаковку."""
def main():
    subtotal = 4200
    discount = 200
    net = subtotal - discount  # CALCULATE
    if net >= 3800:
        packing = 0
    else:
        packing = 120
    total = net + packing
    print("Счёт подготовлен")  # RESULT
    return total


if __name__ == "__main__":
    main()
