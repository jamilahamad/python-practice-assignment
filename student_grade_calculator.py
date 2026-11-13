
name = input("Enter student name: ")

mark1 = int(input("Enter marks for Python: "))
mark2 = int(input("Enter marks for C++: "))
mark3 = int(input("Enter marks for Java: "))

total = mark1 + mark2 + mark3

average = total / 3

if average >= 80:
    grade = "A+"
elif average >= 70:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "F"

print("\n----- Student Result -----")
print(f"Student Name: {name}")
print(f"Total Marks: {total}")
print(f"Average: {average:.2f}")
print(f"Grade: {grade}")
