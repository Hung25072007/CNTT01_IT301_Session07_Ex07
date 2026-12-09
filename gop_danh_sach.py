def append_all(target, source):
    if target is source:
        return 0

    count = 0
    current = source.head

    while current is not None:
        if target.find(current.value) is None:
            target.add_last(current.value)
            count += 1

        current = current.next

    return count
