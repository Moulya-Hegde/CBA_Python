# School Grading System

print("=== School Grading System ===")

# Ask for marks of 5 subjects
marks = []
for i in range(1, 6):
    score = float(input(f"Enter marks for Subject {i}: "))
    marks.append(score)

# Calculate total and percentage
total_marks = sum(marks)
percentage = total_marks / 5

# Determine grade
if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
else:
    grade = "F"

# Print result
print("\n===== Report Card =====")
print(f"Total Marks   : {total_marks}/500")
print(f"Percentage    : {percentage:.2f}%")
print(f"Grade         : {grade}")
print("=======================")
