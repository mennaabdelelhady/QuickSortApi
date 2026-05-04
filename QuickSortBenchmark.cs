using System;
using System.Diagnostics;

class QuickSortBenchmark
{
    private static void Swap(int[] arr, int i, int j)
    {
        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }

    private static int Partition(int[] arr, int low, int high)
    {
        int pivot = arr[high];
        int i = low - 1;

        for (int j = low; j < high; j++)
        {
            if (arr[j] < pivot)
            {
                i++;
                Swap(arr, i, j);
            }
        }

        Swap(arr, i + 1, high);
        return i + 1;
    }

    private static void QuickSortHelper(int[] arr, int low, int high)
    {
        Stack<(int, int)> stack = new Stack<(int, int)>();
        stack.Push((low, high));

        while (stack.Count > 0)
        {
            (int l, int h) = stack.Pop();
            if (l >= h) continue;

            int pivotIndex = Partition(arr, l, h);
            int leftSize = pivotIndex - l;
            int rightSize = h - pivotIndex;

            // Push smaller partition first for better cache locality
            if (leftSize < rightSize)
            {
                if (pivotIndex + 1 < h)
                    stack.Push((pivotIndex + 1, h));
                if (l < pivotIndex - 1)
                    stack.Push((l, pivotIndex - 1));
            }
            else
            {
                if (l < pivotIndex - 1)
                    stack.Push((l, pivotIndex - 1));
                if (pivotIndex + 1 < h)
                    stack.Push((pivotIndex + 1, h));
            }
        }
    }

    static void Main()
    {
        int[] sizes = { 100_000, 500_000, 1_000_000 };
        Random random = new Random(42);

        Console.WriteLine("QuickSort vs Array.Sort Benchmark");
        Console.WriteLine("==================================\n");

        foreach (int size in sizes)
        {
            Console.WriteLine($"Dataset Size: {size:N0} integers");
            Console.WriteLine(new string('-', 50));

            // Generate random data
            int[] data = new int[size];
            for (int i = 0; i < size; i++)
                data[i] = random.Next();

            // Benchmark built-in Array.Sort
            int[] arrayToSort1 = (int[])data.Clone();
            Stopwatch sw1 = Stopwatch.StartNew();
            Array.Sort(arrayToSort1);
            sw1.Stop();

            // Benchmark custom QuickSort
            int[] arrayToSort2 = (int[])data.Clone();
            Stopwatch sw2 = Stopwatch.StartNew();
            QuickSortHelper(arrayToSort2, 0, arrayToSort2.Length - 1);
            sw2.Stop();

            // Verify correctness
            bool isCorrect = VerifyArrays(arrayToSort1, arrayToSort2);

            Console.WriteLine($"Array.Sort:     {sw1.ElapsedMilliseconds,8} ms");
            Console.WriteLine($"Custom QuickSort: {sw2.ElapsedMilliseconds,8} ms");
            Console.WriteLine($"Ratio (QuickSort/Array.Sort): {(double)sw2.ElapsedMilliseconds / sw1.ElapsedMilliseconds:F2}x");
            Console.WriteLine($"Results Match: {isCorrect}");
            Console.WriteLine();
        }

        // Additional test: Already sorted array (worst-case for basic QuickSort)
        Console.WriteLine("Special Case: Already Sorted Array");
        Console.WriteLine("==================================\n");

        int[] sortedData = new int[500_000];
        for (int i = 0; i < sortedData.Length; i++)
            sortedData[i] = i;

        int[] test1 = (int[])sortedData.Clone();
        Stopwatch sw3 = Stopwatch.StartNew();
        Array.Sort(test1);
        sw3.Stop();

        int[] test2 = (int[])sortedData.Clone();
        Stopwatch sw4 = Stopwatch.StartNew();
        QuickSortHelper(test2, 0, test2.Length - 1);
        sw4.Stop();

        Console.WriteLine($"Array.Sort:     {sw3.ElapsedMilliseconds,8} ms");
        Console.WriteLine($"Custom QuickSort: {sw4.ElapsedMilliseconds,8} ms");
        Console.WriteLine($"Ratio (QuickSort/Array.Sort): {(double)sw4.ElapsedMilliseconds / sw3.ElapsedMilliseconds:F2}x");
    }

    static bool VerifyArrays(int[] arr1, int[] arr2)
    {
        if (arr1.Length != arr2.Length) return false;
        for (int i = 0; i < arr1.Length; i++)
            if (arr1[i] != arr2[i]) return false;
        return true;
    }
}
