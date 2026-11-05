def digit_sum(n):
    """Return the sum of all digits in n."""
    total = 0
    while n > 0:
        total = total + n % 10
        n = n // 10

    return total

def reverse_number(n):
    """Return the reversed number."""
    reverses = 0
    while n > 0:
        reverses = reverses * 10 + n % 10
        n = n // 10

    return reverses

def is_palindrome(n):
    """Check whether n is a palindrome."""
    return n == reverse_number(n)

# a. test the three functions with 2026, 12321 and 9875
for num in [2026, 12321, 9875]:
    print(f"{num}: digit sum = {digit_sum(num)}, reversed = {reverse_number(num)}, is palindrome = {is_palindrome(num)}")
    
# b. Count how many palindromes there are from 10 to 999
count = 0

for num in range(10, 1000):
    if is_palindrome(num):
        count += 1

print(f"Palindromes from 10 to 999: {count}")