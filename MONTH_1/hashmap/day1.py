users = [
    'chandu@gmail.com' ,
    'bhuva@gmail.com',
    'ram@gmail.com'
]

def login(email):
    for user in users:
        if user == email:
            return "done"
    return 'not found'
print(login('chandu568@gmail.com'))