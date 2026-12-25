student = {
    'name': 'rupa',
    'age': 21,
    'course': 'BCA',
    'cgpa': 9.32
}

search_key = 'city'
default_value = 'Not Found'

result ={}
for i in student:
    if i ==search_key:
        print(search_key)
        