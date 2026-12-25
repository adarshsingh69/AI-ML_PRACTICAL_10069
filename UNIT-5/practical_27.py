
# Practical 27: Student Exam Performance Prediction

# Student data: Name, Attendance, Internal Marks
students = [
    ("Rahul", 85, 42),
    ("Aman", 60, 25),
    ("Priya", 90, 45),
    ("Rohit", 70, 30),
    ("Neha", 80, 35)
]

print("Student Exam Performance Prediction")
print("------------------------------------")

# Predict examination outcome
for name, attendance, marks in students:

    if attendance >= 75 and marks >= 40:
        result = "Pass"
    else:
        result = "At Risk"

    print(name, "- Attendance:", attendance,
          "%, Marks:", marks, ", Result:", result)

# Output:
# Student Exam Performance Prediction
# ------------------------------------
# Rahul - Attendance: 85 %, Marks: 42 , Result: Pass
# Aman - Attendance: 60 %, Marks: 25 , Result: At Risk
# Priya - Attendance: 90 %, Marks: 45 , Result: Pass
# Rohit - Attendance: 70 %, Marks: 30 , Result: At Risk
# Neha - Attendance: 80 %, Marks: 35 , Result: At Risk

