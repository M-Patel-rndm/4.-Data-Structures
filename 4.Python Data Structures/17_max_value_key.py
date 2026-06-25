students = {
    "Malhar": 85,
    "Rahul": 95,
    "Priya": 88
}

highest = max(students, key=students.get)

print("Top Student:", highest)