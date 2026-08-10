def counting_sort(arr):
    if not arr:
        return []
    
    max_val = max(arr)
    count = [0] * (max_val + 1)
    
    # Store frequency of each element
    for num in arr:
        count[num] += 1
        
    # Reconstruct sorted array
    sorted_arr = []
    for i, freq in enumerate(count):
        sorted_arr.extend([i] * freq)
        
    return sorted_arr

# Example usage
data = [4, 2, 2, 8, 3, 3, 1]
print("Counting Sort:", counting_sort(data))