# QuickSort API

A simple ASP.NET Core Web API that provides a QuickSort endpoint.

## Endpoint

### POST /sort/quicksort

Accepts an array of integers and returns the sorted array using QuickSort.

**Request Body:**
```json
[3, 1, 4, 1, 5, 9, 2, 6]
```

**Response:**
```json
[1, 1, 2, 3, 4, 5, 6, 9]
```

## Running the API

1. Navigate to the `QuickSortApi` folder
2. Run `dotnet run`
3. The API will be available at `https://localhost:5001` (or similar)
4. Swagger UI at `https://localhost:5001/swagger`

## Testing

Use curl or Postman:

```bash
curl -X POST "https://localhost:5001/sort/quicksort" \
     -H "Content-Type: application/json" \
     -d "[3,1,4,1,5,9,2,6]"
```

## Implementation

- Uses iterative QuickSort with randomized pivot for better average-case performance
- Handles empty/null arrays with appropriate error responses
- Includes Swagger documentation for easy testing