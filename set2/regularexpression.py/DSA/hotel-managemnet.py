class Room:
    def __init__(self,R_no,R_type,day,price):
        self.R_no=R_no
        self.R_type = R_type
        self.day = day
        self.__price = price
    def get_price(self):
         return self.__price
    def set_price(self,price):
         self.__price = price
    def calculate_bill(self):
            return self.day * self.__price
    def display(self):
        print("Rooom no is:",self.R_no)
        print("Room type is :",self.R_type)
        print("living days:",self.day)
        print("Room price is:",self.__price)
        print("Calculate bill",self.calculate_bill())
    
n = int(input("Enter the room no:"))
t = input("Enter the room type:")
d = int(input("Enter the no of days:"))
p = float(input("Enter the price:"))
R = Room(n,t,d,p)
R.display()
R.set_price(2000)
print("updated price is :",R.get_price())