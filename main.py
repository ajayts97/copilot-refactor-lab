# a basic bubble sort function
# This function has been refactored for clearer, more efficient sorting.
def bubble_sort(arr):
    """Sort a list in place using an optimized bubble sort."""
    for end in range(len(arr) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if arr[index] > arr[index + 1]:
                arr[index], arr[index + 1] = arr[index + 1], arr[index]
                swapped = True

        if not swapped:
            break

    return arr


# This function has been simplified using a closed-form formula.
def sum_of_squares(n):
    """Return the sum of the squares of the integers from 1 through n."""
    return n * (n + 1) * (2 * n + 1) // 6