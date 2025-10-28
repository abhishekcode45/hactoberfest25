n = int(input())

# Get last digit
last_digit = n % 10

# Apply rounding rules
if last_digit == 0:
    result = n
elif 1 <= last_digit <= 4 or last_digit == 5:
    result = n - last_digit
else:  # last_digit in 6 to 9
    result = n + (10 - last_digit)


print(result)
