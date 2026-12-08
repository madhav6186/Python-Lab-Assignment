age = int(input("Enter age: "))
salary = float(input("Enter monthly salary: "))
score = int(input("Enter credit score: "))

if age < 21 or age > 60:
    print("Not eligible: age criteria")
elif salary < 20000:
    print("Not eligible: low income")
elif score >= 750:
    print("Approved: Gold loan, 8% interest")
elif score >= 650:
    print("Approved: Silver loan, 11% interest")
else:
    print("Rejected: poor credit score")
