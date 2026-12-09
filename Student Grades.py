
students = {}

name = input("Enter student name: ")
grade = input("Enter student grade: ")
students[name] = grade

# Update student grade
name = input("Enter student name to update: ")

if name in students:
    grade = input("Enter new grade: ")
    students[name] = grade
    print("Grade updated successfully!")
else:
    print("Student not found!")

# Display all student grades
print("\nStudent Grades:")

for name, grade in students.items():
    print(name, ":", grade)
