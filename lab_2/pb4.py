# Write a function that takes a number in base 10 as input
# and returns a string containing its binary form.

def decimal_to_binary(n):
    if n == 0:
        return "0"

    binary_digits = []
    while n > 0:
        remainder = n % 2
        binary_digits.append(str(remainder))
        n = n // 2

    return "".join(reversed(binary_digits))

print(decimal_to_binary(25))  # Output: "11001"