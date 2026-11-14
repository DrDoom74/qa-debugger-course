"""Последовательная обработка очереди заявок."""
def take_next(pending):
    request_id = pending.pop(0)
    return request_id


def main():
    pending = [931, 932, 933]
    processed = []
    while pending:  # LOOP
        request_id = take_next(pending)
        processed.append(request_id)
    print("Очередь обработана")  # RESULT
    return processed


if __name__ == "__main__":
    main()
