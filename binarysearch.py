def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        # Avoid potential integer overflow in other languages with: mid = left + (right - left) // 2
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid  # Target found at index mid
        elif arr[mid] < target:
            left = mid + 1  # Target is in the right half
        else:
            right = mid - 1  # Target is in the left half

    return -1  # Target not found

# Example Usage
sorted_nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target = 23
result = binary_search(sorted_nums, target)

print(f"Target {target} found at index:", result)  # Output: 5