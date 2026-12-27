#Create a Python class Account with the following:
#1. Create a constructor to initialize account holder name and balance.
#2. Create a deposit() method to add money to the account.
#3. Create a withdraw() method to withdraw money.
#4. Create a display() method to display the final balance.
#5. Create an object and perform deposit and withdrawal operations.
class Account:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def set_balance(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance = self.__balance+amount
    def withdraw(self,amount):
        try:
            if amount > self.__balance:
                raise ValueError("balance is insufficient:")
            self.__balance = self.__balance - amount
            print("withdrawl successful:")
        except ValueError as e:
            print("Error",e)
        
    def display(self):
        print("Enter the Account holder name of the account holder:",self.name)
        print("Display the current balance:",self.__balance)
C = Account("Rahul",5000000)
C.deposit(5000)
C.withdraw(60000)
C.display()
u = int(input("Enter the update balance:"))
C.set_balance(u)
C.get_balance()
C.display()