#Create an Account class with:
#1. Account holder name
#2. Balance (Private variable)
#3. Constructor
#4. Getter method to display balance.
#5. Setter method to update balance.
class Account:
    def __init__(self,A_name,balance):
        self.A_name = A_name
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def set_balance(self,new_balance):
        self.set_balance=new_balance
    def display(self):
        print("Enter the name of account:",self.A_name)
        print("Enter the balance:",self.__balance)
c = Account("Rahul",40000)
c.display()
c.get_balance()
c.set_balance(50000)
print("updated salary :",c.set_balance)