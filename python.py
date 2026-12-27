#Create a Student class:
#1. Accept student name and marks from user.
#2. Create a method to check marks.
#3. If marks are less than 0 or greater than 100, raise an exception.
#4. Handle exception using try-except.
#5. Otherwise display student details.
#तू code लिही. मी IMCC pattern नुसार तपासेन.
import datetime
import random
class student:
    def __init__(self,S_name):
        self.S_name = S_name
        self.mark = random.randint(0,100)
    def check_marks(self):
        try:
         if self.mark < 0 or self.mark > 100:
            raise ValueError("marks are invalid:")
         print(self.mark)
        except ValueError as e:
           print("error:", e)
    def display(self):
       print("Enter name of studen:",self.S_name)
       print("Enter the marks of the student:",self.mark)
name = input("Enter the name of student:")

c = student(name)
bookingdate = datetime.datetime.now()
print("Booking data is :",bookingdate)
c.check_marks()
c.display()
           

        