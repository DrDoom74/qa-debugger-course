"""Среднее время успешных проверок по пакетам."""
def average_duration(values):
    total = sum(values)
    count = len(values)
    return total / count


def summarize(batch):
    durations = []
    for check in batch["checks"]:
        if check["status"] == "passed":
            durations.append(check["seconds"])
    return average_duration(durations)


def main():
    batches = [
        {"id": 851, "checks": [{"status": "passed", "seconds": 4},
                                {"status": "passed", "seconds": 6}]},
        {"id": 852, "checks": [{"status": "failed", "seconds": 3},
                                {"status": "failed", "seconds": 7}]},
    ]
    results = []
    for batch in batches:
        results.append(summarize(batch))
    print("Сводка подготовлена")
    return results


if __name__ == "__main__":
    main()
