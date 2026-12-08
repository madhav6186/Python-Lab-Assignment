subjects = ["Python", "Maths", "DBMS", "OS", "English"]
marks_list = []
total = 0
passed = 0

for subject in subjects:
    marks = int(input("Enter marks in " + subject + ": "))
    marks_list.append(marks)
    total += marks

    if marks >= 40:
        print("Pass")
        passed += 1
    else:
        print("Fail")

print("Total:", total)
print("Average:", total / 5)
print("Highest:", max(marks_list))
print("Lowest:", min(marks_list))

for i in range(5):
    print(subjects[i], "*" * (marks_list[i] // 10))

if passed == 5:
    print("Result: PASS")
else:
    print("Result: FAIL")
