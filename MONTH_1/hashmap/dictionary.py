# users = [
#     'chandu@gmail.com' ,
#     'bhuva@gmail.com',
#     'ram@gmail.com'
# ]

# def login(email):
#     for user in users:
#         if user == email:
#             return "done"
#     return 'not found'
# print(login('chandu568@gmail.com'))

users = {
   
}

users["ravi@gmail.com"] = "ravi sharma"
users['priya@gmail.com'] = 'priya'
users['chirag@gmail.com'] ='chirag'

print(users['priya@gmail.com'])

del users['chirag@gmail.com']
print(users.keys())
print(users.values())
print(users.items())