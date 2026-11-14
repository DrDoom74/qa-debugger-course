"""Среднее время успешных операций сервиса."""
def average_duration(records):
    successful = []
    for record in records:
        if record["status"] == "ok":
            successful.append(record)
    total = 0
    for record in records:
        total = total + record["duration"]
    average = total // len(successful)  # AVERAGE
    return average  # RETURN


def main():
    records = [{"id": 101, "status": "ok", "duration": 100},
               {"id": 102, "status": "error", "duration": 200},
               {"id": 103, "status": "ok", "duration": 300}]
    average = average_duration(records)
    print("Среднее время:", average)  # RESULT
    return average


if __name__ == "__main__":
    main()
