student = {
    'name': 'rupa',
    'age': 21,
    'course': 'BCA',
    'cgpa': 9.32
}

# empty_list = []
# for i in student:
#     tuple1=(i,student[i])
#     empty_list.append(tuple1)
# print(empty_list)

res = tuple(student.items())
print(list(res))