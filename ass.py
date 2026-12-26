class Room:
    def __init__(self,R_no,R_type):
        self.R_no =R_no
        self.R_type = R_type
    def display(self):
        print("Enter the room no:",self.R_no)
        print("Enter the room type:",self.R_type)
c=Room(101,"AC")
c.display()