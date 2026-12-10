def bubble_sort(numbers):
    # This function has been refactored.
    """Sort a list of numbers in ascending order using bubble sort.

    Args:
        numbers: A mutable sequence of comparable numbers.

    Returns:
        The sorted sequence after sorting it in place.
    """
    for i in range(len(numbers)):
        swapped = False

        for j in range(0, len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers


def sum_of_squares(numbers):
    # This function has been simplified.
    """Calculate the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)
