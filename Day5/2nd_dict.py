student = {
    "name": "Rohan",
    "age": 22,
    "city": "Dhaka"
}
print(student.keys())
print(student.values())
print(list(student.items()))
print(student.get("name"))
student.update({"age": 25})
print(student)
print(student.values())