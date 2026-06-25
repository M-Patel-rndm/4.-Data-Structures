students = {
    "Malhar": 85,
    "Rahul": 90
}

reversed_dict = {}

for key, value in students.items():
    reversed_dict[value] = key

print("Reversed Dictionary:", reversed_dict)