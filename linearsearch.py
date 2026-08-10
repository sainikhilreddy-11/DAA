def insertion_sort(arr):
    # Traverse through 1 to len(arr)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Move elements of arr[0..i-1] that are greater than key
        # to one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            
        # Place key at after the element smaller than it
        arr[j + 1] = key
        
    return arr

# Example
numbers = [12, 11, 13, 5, 6]
print("Original:", numbers)
insertion_sort(numbers)
print("Sorted:  ", numbers)