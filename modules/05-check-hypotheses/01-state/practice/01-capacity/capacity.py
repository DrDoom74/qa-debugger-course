"""Проверка доступных мест для новой заявки."""
def main():
    capacity = 24
    reserved = [5, 7, 4]
    requested = 8
    available = capacity - len(reserved)
    allowed = requested <= available  # DECIDE
    if allowed:
        remaining = available - requested
    else:
        remaining = available
    print("Заявка проверена")  # RESULT
    return remaining


if __name__ == "__main__":
    main()
