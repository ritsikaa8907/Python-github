
n = int(input("Enter number of marks: "))

marks = []
for i in range(n):
    m = int(input("Enter mark: "))
    marks.append(m)

print("\nOriginal marks list:", marks)

sorted_marks = sorted(marks, reverse=True)
top3_sorted = sorted_marks[:3]

print("\nUsing sorted():")
print("Top 3 marks:", top3_sorted)
print("Original list after sorted():", marks)

marks_copy = marks.copy()
marks_copy.sort(reverse=True)
top3_sort = marks_copy[:3]

print("\nUsing list.sort() on copied list:")
print("Top 3 marks:", top3_sort)
print("Copied list after sort():", marks_copy)
print("Original list remains unchanged:", marks)
