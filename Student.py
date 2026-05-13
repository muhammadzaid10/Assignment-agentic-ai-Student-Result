student_name: str = input("Enter the student's name: ")
student_roll_number: str = input("Enter the student's roll number: ")

English_marks: float = float(input("Enter the marks obtained in English: "))
Math_marks: float = float(input("Enter the marks obtained in Math: "))
Science_marks: float = float(input("Enter the marks obtained in Science: "))
Urdu_marks: float = float(input("Enter the marks obtained in Urdu: "))
Social_Studies_marks: float = float(input("Enter the marks obtained in Social Studies: "))
Islamic_Studies_marks: float = float(input("Enter the marks obtained in Islamic Studies: "))
Sindhi_marks: float = float(input("Enter the marks obtained in Sindhi: "))

Obtained_marks: float = (English_marks + Math_marks + Science_marks + Urdu_marks + Social_Studies_marks + Islamic_Studies_marks + Sindhi_marks)

Total_marks: float = 700

Percentage = (Obtained_marks / Total_marks) * 100

if Percentage >= 90:
    Grade = "A+"
    result = "Excellent"
elif Percentage >= 80:
    Grade = "A"
    result = "Very Good"
elif Percentage >= 70:
    Grade = "B"
    result = "Good"
elif Percentage >= 60:
    Grade = "C"
    result = "Average"
elif Percentage >= 50:
    Grade = "D"
    result = "Below Average"
else:
    Grade = "F"
    result = "Fail"

print("Student Name: ", student_name)
print("Student Roll Number: ", student_roll_number)
print("Percentage: ", Percentage)
print("Grade: ", Grade)
print("Result: ", result)
print("Obtained Marks: ", Obtained_marks)
print("Total Marks: ", Total_marks)