
n = int(input("Enter number of elements: "))

numbers = []
for i in range(n):
    num = int(input("Enter an integer: "))
    numbers.append(num)

total = sum(numbers)
average = total / n
minimum = min(numbers)
maximum = max(numbers)

print("Sum =", total)
print("Average =", average)
print("Minimum =", minimum)
print("Maximum =", maximum)
