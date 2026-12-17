# Student Profile & Marks Calculator

print("=" * 40)
print("       STUDENT PROFILE SYSTEM")
print("=" * 40)

# Taking student information
name = input("Enter your name: ")
age = int(input("Enter your age: "))
course = input("Enter your course: ")
college = input("Enter your college name: ")

# Taking subject marks
print("\nEnter your marks (out of 100):")

python_marks = float(input("Python: "))
math_marks = float(input("Mathematics: "))
computer_marks = float(input("Computer Science: "))

# Calculating total and percentage
total_marks = python_marks + math_marks + computer_marks
percentage = total_marks / 3

# Displaying student profile
print("\n" + "=" * 40)
print("          STUDENT REPORT")
print("=" * 40)

print(f"Name       : {name}")
print(f"Age        : {age}")
print(f"Course     : {course}")
print(f"College    : {college}")

print("-" * 40)

print(f"Python          : {python_marks}/100")
print(f"Mathematics     : {math_marks}/100")
print(f"Computer Science: {computer_marks}/100")

print("-" * 40)

print(f"Total Marks : {total_marks}/300")
print(f"Percentage  : {percentage:.2f}%")

print("=" * 40)
print("       REPORT GENERATED SUCCESSFULLY")
print("=" * 40)