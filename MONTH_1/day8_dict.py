# marks = [
#     phy =75,
# ]

student = {

}
# print(student)

# # empty_d = {}
# # print(empty_d)

# student["Grade"] = ['A','B','C']
# print(student)


student['id'] = 101
student['name'] = 'rupa'
student['age'] = 21
student['marks'] = 100

print(student)

student.update({
    'city': 'delhi',
    'grade': 'A'
})

print(student)

# print(student['name'])
# print(student['id'])

# print(student.keys())
# print(student.values())
# print(student.items())

# for key , value in student.items():
#     print(key , ":" , value)

# student['id'] = 102
# print(student)
del student['age']
print(student)