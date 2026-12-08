name = input("Enter employee name: ")
eid = input("Enter employee ID: ")
basic = float(input("Enter basic salary: "))
hra = float(input("Enter HRA: "))
travel = float(input("Enter travel allowance: "))
pf = float(input("Enter PF deduction: "))

allowances = hra + travel
gross = basic + allowances
net = gross - pf

print("Employee:", name)
print("Employee ID:", eid)
print("Basic salary:", basic)
print("Total allowances:", allowances)
print("Gross salary:", gross)
print("PF deduction:", pf)
print("Net salary:", net)
