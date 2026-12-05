max(1,2,3,-34,453,22)


def our_max(first, *rest):
    biggest = first
    for value in rest:
        if value> biggest:
            biggest = value
    return biggest