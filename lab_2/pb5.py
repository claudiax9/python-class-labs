# Write a function that validates if a number is a palindrome.

def is_palindrome(n):
    if n < 0:
        return False

    original_n = n
    reversed_n = 0

    while n > 0:
        last_digit = n % 10
        reversed_n = (reversed_n * 10) + last_digit
        n = n // 10

    return original_n == reversed_n

print(is_palindrome(121))  # true
print(is_palindrome(-121))  # false
print(is_palindrome(10))  # false