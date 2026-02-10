
n = int(input("Enter number of elements: "))


lst = []
for i in range(n):
    element = int(input("Enter element: "))
    lst.append(element)

print("\nOriginal list:", lst)


print("First three elements:", lst[:3])
print("Last three elements:", lst[-3:])
print("Every 2nd element:", lst[::2])
print("Reversed list:", lst[::-1])
print("Middle elements (excluding first and last):", lst[1:-1])
