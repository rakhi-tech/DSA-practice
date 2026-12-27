#Create an Account class:
#1. Accept Account Holder Name.
#2. Generate a random 6-digit Account Number using random.
#3. Use constructor.
#4. Create display method.
#5. Display name and account number.
import random
class Account:
    def __init__(self,name):
        self.name = name
        self.accountNumber = random.randint(100000,1000000)
    def display(self):
        print("Enter the name of account hodlder",self.name)
        print("The account number is",self.accountNumber)
a = Account("Rahul")
a.display()
