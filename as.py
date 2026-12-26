#Write the code for this question:

#Create a Student class with:
#- Student ID
#- Student Name
#- Constructor
#- Display method
#Create one object and display student details.
class Student:
    def __init__(self,s_id,s_name):
        self.s_id = s_id
        self.s_name = s_name
    def display(self):
        print("Enter the student id:",self.s_id)
        print("Enter the student name:",self.s_name)
s = int(input("Enter the room no:"))
n = input("Enter the name:")
s = Student(s,n)
s.display()
