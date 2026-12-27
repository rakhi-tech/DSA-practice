#Create two classes Student and College.
#1. College class should contain college name and location.
#2. Create a method display_college().
#3. Student class should contain student name and a College object.
#4. Create a method display_student() that calls display_college() using delegation.
#5. Create objects and display all details.
#Expected Output:
class college:
    def __init__(self,college_name,location):
        self.college_name = college_name
        self.location = location
    def display_college(self):
        print("Enter the college name :",self.college_name)
        print("Enter the loaction of college: ",self.location)

class student:
    def __init__(self,name,college):
        self.name = name
        self.college = college
    def display(self):
        print("Enter the name of studen:",self.name)
        self.college.display_college()
c = college("Imcc","pune")
s = student("Rahul",c)
s.display()