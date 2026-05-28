student = {
    "name": "Navya",
    "age": 18,
    "course": "CSE",
    "marks": [92, 88, 95]
}

print("Initial dictionary:", student)

# to add a new key-value pair
student["city"] = "Hyderabad"
print("After adding city:", student)

# to update a value
student["age"] = 19
print("After updating age:", student)

# to remove a key-value pair
student.pop("course")
print("After removing course:", student)

# to get a value using key
print("Name:", student.get("name"))

# to get all keys
print("Keys:", student.keys())

# to get all values
print("Values:", student.values())

# to get all items
print("Items:", student.items())

# to copy dictionary
copy_student = student.copy()
print("Copied dictionary:", copy_student)

# to clear dictionary
student.clear()
print("After clearing dictionary:", student)
