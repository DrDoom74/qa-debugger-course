"""Подготовка счёта из стоимости товаров и доставки."""
def calculate_net(prices):
    subtotal = sum(prices)
    return subtotal - 200


def calculate_delivery(weight):
    fee = 180
    if weight > 5:  # WEIGHT
        fee = fee + 120
    return fee


def make_invoice(net, delivery):
    total = net + delivery  # COMBINE
    return total


def main():
    prices = [1200, 900, 1100]
    weight = 7
    total = make_invoice(calculate_net(prices), calculate_delivery(weight))  # CALLS
    print("Счёт подготовлен")  # RESULT
    return total


if __name__ == "__main__":
    main()
