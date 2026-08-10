def factorial_iterative(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Example usage:
num = 5
print(f"The factorial of {num} is {factorial_iterative(num)}")
# Output: The factorial of 5 is 120
def factorial_recursive(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

# Example usage:
num = 5
print(f"The factorial of {num} is {factorial_recursive(num)}")
# Output: The factorial of 5 is 120
