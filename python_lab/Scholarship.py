name = input("Enter student name: ")
marks = float(input("Enter marks percentage: "))
income = float(input("Enter annual family income: "))

if marks >= 90 and income <= 200000:
    category = "Full scholarship"
elif marks >= 80 and income <= 300000:
    category = "75% scholarship"
elif marks >= 70 and income <= 400000:
    category = "50% scholarship"
elif marks >= 60:
    category = "Merit consideration"
else:
    category = "Not eligible"

print("Student:", name)
print("Scholarship category:", category)
