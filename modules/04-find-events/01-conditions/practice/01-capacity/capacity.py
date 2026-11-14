"""Подбор заявок на резервирование мест."""
def main():
    requests = [
        {"id": 811, "capacity": 20, "reserved": [4, 5], "requested": 6},
        {"id": 812, "capacity": 18, "reserved": [7, 3], "requested": 8},
        {"id": 813, "capacity": 15, "reserved": [6, 4], "requested": 7},
        {"id": 814, "capacity": 12, "reserved": [2, 3], "requested": 9},
    ]
    accepted = []
    for request in requests:
        allowed = request["requested"] <= request["capacity"]  # DECIDE
        if allowed:
            accepted.append(request["id"])
        last_id = request["id"]  # RESULT
    print("Заявки проверены")
    return accepted


if __name__ == "__main__":
    main()
