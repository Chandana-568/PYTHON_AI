# signups=[
#     'chandana@gmail.com',
#     'rupa@gmail.com',
#     'ravi@gmail.com',
#     'raj@gmail.com',
#     'raj@gmail.com',
#     'raj@gmail.com',
#     'chandana@gmail.com',
#     'chandana@gmail.com',
# ]

# def remove_dup(emails):
#     seen = set()
#     unique_list=[]
#     for email in emails:
#         if email not in seen:
#             unique_list.append(email)
#             seen.add(email)
#             print("welcome note sent",email)
#     return unique_list

# result = remove_dup(signups)
# print(result)


signups= [
    'chandu@gmail.com',
    'chandu@gmail.com',
    'chandu@gmail.com',
    'ravi@gmail.com',
    'priya@gmai.com',
    'priya@gmai.com',
    'priya@gmai.com',
    'ram@gmail.com',

]

def remove_dup(emails):
    seen = set()
    unique_list = []
    for email in emails:
        if email not in seen:
            unique_list.append(email)
            seen.add(email)
    return unique_list
result = remove_dup(signups)
print(result)