# Function using 1 iteration (direct multiplication)
def multiply_once(a, b):
    return a * b

# Function using N iterations (repeated addition)
def multiply_n_times(a, b):
    result = 0
    for i in range(abs(b)):
        result += a
    # Handle negative numbers
    if b < 0:
        result = -result
    return result

# Taking input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Calling functions
result1 = multiply_once(num1, num2)
result2 = multiply_n_times(num1, num2)

# Output
print("Using 1 iteration:", result1)
print("Using N iterations:", result2)
