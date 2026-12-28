class Emp_salary:
    def __init__(self, month_salary):
        self.month_salary = month_salary

    def annual_salary(self):
       return self.month_salary * 12

emp1 = Emp_salary(25000)

print(emp1.annual_salary())