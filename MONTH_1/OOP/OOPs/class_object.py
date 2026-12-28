s1_n ='chandana'
s1_m = 25
s1_a= 90

s2_n ='rupa'
s2_m = 98
s2_a= 85

def calculate_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 75:
        return 'B'
    else:
        return 'C'

def update_marks(old_marks, new_marks):
    return new_marks

print("student: ", s1_n)
print('marks: ', s1_m)
print("Grade: ", calculate_grade(s1_m))
print('attendance: ',s1_a)
print()

print("student: ", s2_n)
print('marks: ', s2_m)
print("Grade: ", calculate_grade(s2_m))
print('attendance: ',s2_a)
print()

s1_m = update_marks(s1_m, 99)
print("after update")
print("student: ", s1_n)
print('marks: ', s1_m)
print("Grade: ", calculate_grade(s1_m))
print('attendance: ',s1_a)
print()
