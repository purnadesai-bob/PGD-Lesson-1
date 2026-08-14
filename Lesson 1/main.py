print("Hi")

student={
 "name": "Viren",
 "age": 11,
 "hobby": "reading books"
}

print(student)

print(student.keys())

print(student.values())

print(student["age"])

print(student["hobby"])

for key in student.keys():
    print(key, ":", student[key])

if "marks" in student:
    print("key exists")
else:
    print("key does not exist")