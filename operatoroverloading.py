#1. Create an Employee class.
#2. Initialize employee name and salary.
#3. Implement __add__() method.
#4. Add salaries of two employees using + operator.
#5. Display total salary.
class Employee:
    def __init__(self,E_name,salary):
        self.E_name = E_name
        self.salary = salary
    def __add__(self,other):
        return self.salary + other.salary
e1 = Employee("rahul",1000000)
e2 = Employee("rakhi",50000)
result = e1 + e2
print("The total salary is :",result)