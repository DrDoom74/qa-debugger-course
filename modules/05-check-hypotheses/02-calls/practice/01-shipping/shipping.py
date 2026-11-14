"""Расчёт тарифа доставки с отдельной надбавкой за вес."""
def goods_total(prices):
    return sum(prices)


def shipping_fee(weight, limit):
    extra = weight - limit
    fee = 200
    if extra > 0:  # CHECK_WEIGHT
        fee = fee + extra * 40
    return fee


def payable(goods, shipping):
    total = goods + shipping
    return total


def main():
    prices = [800, 1200, 500]
    measured_weight = 8
    package_weight = 2
    limit = 5
    total = payable(goods_total(prices), shipping_fee(measured_weight - package_weight, limit))  # CALLS
    print("Заказ рассчитан")  # RESULT
    return total


if __name__ == "__main__":
    main()
