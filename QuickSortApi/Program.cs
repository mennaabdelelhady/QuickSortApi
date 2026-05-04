using System.Diagnostics;
//using Microsoft.OpenApi.Models;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
// Learn more about configuring Swagger/OpenAPI at https://aka.ms/aspnetcore/swashbuckle
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

var app = builder.Build();

// Configure the HTTP request pipeline.
if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI();
}

app.UseHttpsRedirection();

app.MapPost("/sort/quicksort", (int[] numbers) =>
{
    if (numbers == null || numbers.Length == 0)
    {
        return Results.BadRequest("Array cannot be null or empty");
    }

    var sorted = QuickSort(numbers);
    return Results.Ok(sorted);
})
.WithName("QuickSort");

app.Run();

static int[] QuickSort(int[] arr)
{
    var data = arr.ToArray();
    QuickSortInPlace(data, 0, data.Length - 1);
    return data;
}

static void QuickSortInPlace(int[] data, int low, int high)
{
    var stack = new Stack<(int, int)>();
    stack.Push((low, high));

    var random = new Random();

    while (stack.Count > 0)
    {
        (low, high) = stack.Pop();
        if (low >= high) continue;

        int pivotIndex = Partition(data, low, high, random);
        int leftSize = pivotIndex - low;
        int rightSize = high - pivotIndex;

        if (leftSize < rightSize)
        {
            if (pivotIndex + 1 < high)
                stack.Push((pivotIndex + 1, high));
            if (low < pivotIndex - 1)
                stack.Push((low, pivotIndex - 1));
        }
        else
        {
            if (low < pivotIndex - 1)
                stack.Push((low, pivotIndex - 1));
            if (pivotIndex + 1 < high)
                stack.Push((pivotIndex + 1, high));
        }
    }
}

static int Partition(int[] data, int low, int high, Random random)
{
    int pivotIndex = random.Next(low, high + 1);
    (data[pivotIndex], data[high]) = (data[high], data[pivotIndex]);
    int pivot = data[high];

    int storeIndex = low;
    for (int i = low; i < high; i++)
    {
        if (data[i] < pivot)
        {
            (data[storeIndex], data[i]) = (data[i], data[storeIndex]);
            storeIndex++;
        }
    }

    (data[storeIndex], data[high]) = (data[high], data[storeIndex]);
    return storeIndex;
}
