marks = {}

for i in range(4):
    name = input("Enter student name: ")
    marks[name] = int(input("Enter marks: "))

print("Dictionary:", marks)

name = input("Enter new student name: ")
marks[name] = int(input("Enter marks: "))

name = input("Enter student to update: ")
marks[name] = int(input("Enter new marks: "))

print("Updated dictionary:", marks)

name = input("Enter student to search: ")
print(marks.get(name, "Student not found"))

name = input("Enter student to remove: ")
print(marks.pop(name, "Student not found"))

print("Names:", marks.keys())
print("Marks:", marks.values())
print("Items:", marks.items())

topper = max(marks, key=marks.get)

print("Topper:", topper, marks[topper])
print("Average:", sum(marks.values()) / len(marks))
