"""Проверка лимита заказа после служебного резерва."""
def check_order(limit, reserved, requested):
    limit = limit - reserved
    allowed = requested <= limit
    return allowed  # DECISION


def main():
    limit = 20
    reserved = 6
    requested = 16
    allowed = check_order(limit, reserved, requested)
    print("Проверка завершена")  # RESULT
    return allowed


if __name__ == "__main__":
    main()
