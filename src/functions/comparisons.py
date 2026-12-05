def is_equal(a, b):
    # Check if a is equal to b.
    return a == b
    pass


def is_greater(a, b):
    # Check if a is greater than b.
    return a > b
    pass


def is_less(a, b):
    # Check if a is less than b.

    return a < b
    pass


def is_between(value, lower, upper):
    # Check if value is between lower and upper, including both ends.
    return lower < value < upper

    pass


def compare(a, b):
    if a < b:
        return " a jest mniejsze niz b"
    elif a > b:
        return " a jest większe od b"
    else:
        return "a równe b"
    
    pass


def are_all_equal(values):
    # Check if all values are the same.

    return all(v == values[0]for v in values)
 #!!!!!!
    pass


def max_of_three(a, b, c):
    # Return max values a, b, c
    return max(a, b, c)
    pass
