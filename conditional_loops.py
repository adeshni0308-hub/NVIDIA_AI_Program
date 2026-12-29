
# Conditional Statements and Loops

num = int(input("Enter a number: "))

# Conditional Statement
if num > 0:
    print("The number is Positive")
elif num < 0:
    print("The number is Negative")
else:
    print("The number is Zero")

# Even or Odd
if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")

# For Loop - Multiplication Table
print("\nMultiplication Table")

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# While Loop - Countdown
print("\nCountdown")

count = 5

while count >= 1:
    print(count)
    count = count - 1

print("Completed!")
