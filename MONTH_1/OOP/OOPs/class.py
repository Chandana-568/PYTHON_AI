class student:
    def __init__(self, name , marks, attendance):
        self.name = name
        self.marks =marks
        self.attendance = attendance


    def calculate_grade(self):
        if self.marks >= 90:
            return 'A'
        elif self.marks >= 75:
            return 'B'
        else:
            return 'C'
        

s1 = student('chandana' ,85 , 90)
print(s1.calculate_grade())

# s2 = student('rupa' , 11, 90)
# print(s1.name)
# print(s2.name)