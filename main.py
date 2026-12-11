"""Small utility functions for sorting values and summing squares."""


def bubble_sort(values):
    """Return a sorted copy of a list using the bubble sort algorithm.

    Args:
        values: Iterable of comparable numeric values.

    Returns:
        A new list containing the values in ascending order.
    """
    values = values.copy()
    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers in a list.

    Args:
        numbers: Iterable of numeric values.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)
