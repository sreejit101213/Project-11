print("Enter a number: ")
# Take input and convert it to an integer
# The int() function handles potential negative signs initially
num = int(input())

# Use a temporary variable to perform operations
temp_num = abs(num) # Work with the absolute value to handle negative inputs
count = 0

# Handle the special case where the input number is 0
if temp_num == 0:
    count = 1
else:
    # Pattern: repeatedly perform floor division by 10
    while temp_num != 0:
        temp_num //= 10
        count += 1

print("Number of digits:", count)
