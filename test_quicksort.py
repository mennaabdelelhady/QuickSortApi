import random
import unittest

from quicksort import quicksort, mergesort, bubblesort


class TestQuickSort(unittest.TestCase):
    def test_empty_array(self):
        """An empty list should remain empty after sorting."""
        data = []
        sorted_data = quicksort(data)
        self.assertEqual(sorted_data, [])
        self.assertEqual(data, [])  # original list should remain unchanged

    def test_single_element(self):
        """A list with one element should be unchanged after sorting."""
        data = [42]
        sorted_data = quicksort(data)
        self.assertEqual(sorted_data, [42])

    def test_already_sorted_array(self):
        """A sorted list should remain sorted."""
        data = [1, 2, 3, 4, 5]
        sorted_data = quicksort(data)
        self.assertEqual(sorted_data, [1, 2, 3, 4, 5])

    def test_reverse_sorted_array(self):
        """A reverse-sorted list should be returned in ascending order."""
        data = [5, 4, 3, 2, 1]
        sorted_data = quicksort(data)
        self.assertEqual(sorted_data, [1, 2, 3, 4, 5])

    def test_array_with_duplicates(self):
        """A list containing duplicate values should preserve the correct sorted order."""
        data = [3, 1, 2, 3, 1, 4, 2]
        sorted_data = quicksort(data)
        self.assertEqual(sorted_data, [1, 1, 2, 2, 3, 3, 4])

    def test_large_dataset(self):
        """A larger dataset should be sorted correctly and efficiently."""
        data = list(range(1000, 0, -1))
        expected = list(range(1, 1001))
        sorted_data = quicksort(data)
        self.assertEqual(sorted_data, expected)
        self.assertEqual(len(sorted_data), len(data))


class TestMergeSort(unittest.TestCase):
    def test_empty_array(self):
        data = []
        sorted_data = mergesort(data)
        self.assertEqual(sorted_data, [])

    def test_single_element(self):
        data = [42]
        sorted_data = mergesort(data)
        self.assertEqual(sorted_data, [42])

    def test_already_sorted_array(self):
        data = [1, 2, 3, 4, 5]
        sorted_data = mergesort(data)
        self.assertEqual(sorted_data, [1, 2, 3, 4, 5])

    def test_reverse_sorted_array(self):
        data = [5, 4, 3, 2, 1]
        sorted_data = mergesort(data)
        self.assertEqual(sorted_data, [1, 2, 3, 4, 5])

    def test_array_with_duplicates(self):
        data = [3, 1, 2, 3, 1, 4, 2]
        sorted_data = mergesort(data)
        self.assertEqual(sorted_data, [1, 1, 2, 2, 3, 3, 4])

    def test_large_dataset(self):
        data = list(range(1000, 0, -1))
        expected = list(range(1, 1001))
        sorted_data = mergesort(data)
        self.assertEqual(sorted_data, expected)


class TestBubbleSort(unittest.TestCase):
    def test_empty_array(self):
        data = []
        sorted_data = bubblesort(data)
        self.assertEqual(sorted_data, [])

    def test_single_element(self):
        data = [42]
        sorted_data = bubblesort(data)
        self.assertEqual(sorted_data, [42])

    def test_already_sorted_array(self):
        data = [1, 2, 3, 4, 5]
        sorted_data = bubblesort(data)
        self.assertEqual(sorted_data, [1, 2, 3, 4, 5])

    def test_reverse_sorted_array(self):
        data = [5, 4, 3, 2, 1]
        sorted_data = bubblesort(data)
        self.assertEqual(sorted_data, [1, 2, 3, 4, 5])

    def test_array_with_duplicates(self):
        data = [3, 1, 2, 3, 1, 4, 2]
        sorted_data = bubblesort(data)
        self.assertEqual(sorted_data, [1, 1, 2, 2, 3, 3, 4])

    def test_large_dataset(self):
        data = list(range(100, 0, -1))  # Smaller for BubbleSort
        expected = list(range(1, 101))
        sorted_data = bubblesort(data)
        self.assertEqual(sorted_data, expected)


if __name__ == "__main__":
    unittest.main()
