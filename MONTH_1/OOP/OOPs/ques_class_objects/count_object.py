class student:
    count = 0

    def __init__(self):
        student.count += 1

        

obj1 = student()
obj2 = student()
obj3 = student()

print(student.count)