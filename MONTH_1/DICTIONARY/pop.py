student = {
    'name': 'rupa',
    'age': 21,
    'course': 'BCA',
    'cgpa': 9.32
}

remove_key = 'age'

removed_value = None

for key in student:
    if key == remove_key:
        remove_key = student[key]
        break
if remove_key is not None:
    del student[remove_key]
    print("Removed value:", removed_value)
    print("Updated dictionary:", student)