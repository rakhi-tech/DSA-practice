#Online Shopping Order Management System

#Create a Python program for an online shopping order system.

#1. Create a class named Order with:
#- Order ID
#- Product Name
#- Quantity
#- Available Stock
#2. Create the following methods:
#- place_order() – Place the customer order.
#- update_stock() – Update available stock after successful order.
#- display_order() – Display order details.
#3. Handle the following exceptions:
#- Invalid Order ID.
#- Quantity less than or equal to zero.
#- Ordered quantity greater than available stock.
#4. Create two threads:
#- Order Processing Thread.
#- Stock Update Thread.
#5. Display the updated stock after order processing.
class Order:
    def __init__(self,o_id,o_name,qty,avail_stock):
        self.o_id = o_id
        self.o_name=o_name
        self.qty=qty
        self.avail_stock = avail_stock
    def place_order(self):
    def update_stock(self):
    def display(self):