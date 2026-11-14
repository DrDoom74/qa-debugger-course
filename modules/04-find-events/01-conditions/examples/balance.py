"""Списание товара при обработке заявок."""
def main():
    available = 12
    requests = [{"id": 801, "quantity": 3}, {"id": 802, "quantity": 4},
                {"id": 803, "quantity": 6}, {"id": 804, "quantity": 1}]
    for request in requests:
        available = available - request["quantity"]  # APPLY
        processed_id = request["id"]  # CHECK
    print("Заявки обработаны")
    return available


if __name__ == "__main__":
    main()
