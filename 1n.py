
"""name = input("Enter your name: ")
print("Hello,", name)


age_str = input("Enter your age: ")
age = int(age_str)
next_year = age + 1
print("Next year you will be", next_year)

gpa = 3.756
print(f"Student: {name}")
print(f"GPA: {gpa:.2f}")     # 2 decimal places
print(f"Age in 5 years: {age+5}") """





"""m1 = float(input("Enter Module 1 Mark: "))
m2 = float(input("Enter Module 2 Mark: "))
m3 = float(input("Enter Module 3 Mark: "))

average = (m1 + m2 + m3) / 3

print("Average :", format(average, ".2f"))"""


m1 = float(input("Enter Module 1 Mark: "))
m2 = float(input("Enter Module 2 Mark: "))
m3 = float(input("Enter Module 3 Mark: "))

average = (m1 + m2 + m3) / 3
total = m1 + m2 + m3

if average >= 75:
    grade = "Distinction"
elif average >= 50:
    grade = "Pass"
else:
    grade = "Fail"

print(f"Average : {average:.2f}")
print("Grade :", grade)
print(f"Total Marks: {total:.2f}")
print("\n--- Student Result ---")