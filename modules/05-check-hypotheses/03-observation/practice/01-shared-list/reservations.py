"""Расчёт свободных мест с предварительной заявкой."""
def main():
    capacity = 30
    confirmed = [6, 4]
    preview = confirmed
    pending = 5
    available_before = capacity - sum(confirmed)
    preview.append(pending)  # PREVIEW
    available_after = capacity - sum(confirmed)
    print("Предварительный расчёт завершён")  # RESULT
    return available_before, available_after


if __name__ == "__main__":
    main()
