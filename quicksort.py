import random
import sys


def quicksort(arr):
    """Return a sorted copy of arr using randomized QuickSort."""
    data = list(arr)
    _quicksort_inplace(data, 0, len(data) - 1)
    return data


def mergesort(arr):
    """Return a sorted copy of arr using MergeSort."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])

    return _merge(left, right)


def _merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def bubblesort(arr):
    """Return a sorted copy of arr using BubbleSort."""
    data = list(arr)
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def _partition(data, low, high):
    pivot_index = random.randint(low, high)
    data[pivot_index], data[high] = data[high], data[pivot_index]
    pivot = data[high]

    store_index = low
    for i in range(low, high):
        if data[i] < pivot:
            data[store_index], data[i] = data[i], data[store_index]
            store_index += 1

    data[store_index], data[high] = data[high], data[store_index]
    return store_index


def _quicksort_inplace(data, low, high):
    stack = [(low, high)]

    while stack:
        low, high = stack.pop()
        if low >= high:
            continue

        pivot_index = _partition(data, low, high)
        left_size = pivot_index - low
        right_size = high - pivot_index

        if left_size < right_size:
            if pivot_index + 1 < high:
                stack.append((pivot_index + 1, high))
            if low < pivot_index - 1:
                stack.append((low, pivot_index - 1))
        else:
            if low < pivot_index - 1:
                stack.append((low, pivot_index - 1))
            if pivot_index + 1 < high:
                stack.append((pivot_index + 1, high))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python quicksort.py <algorithm> [numbers...]")
        print("Algorithms: quicksort, mergesort, bubblesort")
        print("Example: python quicksort.py quicksort 3 5 2 6 1")
        sys.exit(1)

    algorithm = sys.argv[1].lower()
    if algorithm not in ['quicksort', 'mergesort', 'bubblesort']:
        print("Invalid algorithm. Choose from: quicksort, mergesort, bubblesort")
        sys.exit(1)

    if len(sys.argv) > 2:
        try:
            sample = [int(x) for x in sys.argv[2:]]
        except ValueError:
            print("Invalid numbers. Please provide integers.")
            sys.exit(1)
    else:
        sample = [33, 10, 55, 71, 29, 2, 18, 42]

    print("Original:", sample)

    if algorithm == 'quicksort':
        sorted_data = quicksort(sample)
    elif algorithm == 'mergesort':
        sorted_data = mergesort(sample)
    elif algorithm == 'bubblesort':
        sorted_data = bubblesort(sample)

    print("Sorted:", sorted_data)
