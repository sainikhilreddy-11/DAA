def bubble_sort(arr):
    n = len(arr)
    # Make a copy so we don't modify original array in place if desired
    arr = arr.copy()
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no two elements were swapped, array is already sorted
        if not swapped:
            break
            
    return arr

# Example usage
data = [64, 34, 25, 12, 22, 11, 90]
print("Bubble Sort:", bubble_sort(data))