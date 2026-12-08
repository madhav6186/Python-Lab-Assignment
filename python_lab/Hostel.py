days = int(input("Enter number of days: "))
rate = float(input("Enter daily mess rate: "))

present = 0
absent = 0

for day in range(1, days + 1):
    print("Day:", day)
    answer = input("Did you eat? (y/n): ")

    if answer == "y":
        present += 1
    else:
        absent += 1

bill = present * rate

if absent > 5:
    discount = bill * 0.10
else:
    discount = 0

print("Days present:", present)
print("Days absent:", absent)
print("Total bill:", bill)
print("Discount:", discount)
print("Final amount:", bill - discount)
