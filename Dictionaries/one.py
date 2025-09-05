students = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "David": 95
}

topper = max(students, key=students.get)
print("Topper:", topper, "with marks", students[topper])
