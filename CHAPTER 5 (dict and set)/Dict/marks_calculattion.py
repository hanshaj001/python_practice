# Dictionary — Student Marks Management
# Difficulty: Beginner to Intermediate

# You have a dictionary containing students and their exam marks.
# students = {    "Ram": 75,    "Sita": 90,    "Hari": 45,    "Gita": 82}


# Your task:

# Write a Python program that:
# 1. Adds a new student "Ravi" with 88 marks.
# 2. Updates Hari's marks from 45 to 60.
# 3. Finds and displays the student with the highest marks.
# 4. Calculates and displays the average marks of all students.
# 5. Displays the names of students who scored at least 80 marks.
# Expected results:
# - Highest scorer: Sita — 90
# - Average marks: 79.0
# - Students scoring at least 80: Sita, Gita, Ravi
# Hint: Explore dictionary assignment, items(), max(), and loops.

students = {
    "Ram": 75,
    "Sita": 90,
    "Hari": 45,
    "Gita": 82
}

students["Ravi"] = 88 
students["Hari"] = 60

topper_name = max(students,key=students.get)
print(topper_name," - ", students[topper_name])

total_marks = sum(students.values())
print("Average:")
print(total_marks/len(students))

for name,marks in students.items():
    if students[name]>=80:
        print([name])
