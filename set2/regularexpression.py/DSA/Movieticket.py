#Create a Python program for a movie ticket booking system.
#1. Accept Customer Name, Number of Tickets and Ticket Price.
#2. Calculate and display the total ticket cost.
#3. Handle exceptions:
  # - Customer name should not be empty.
   #- Number of tickets should be greater than 0.
   #- Ticket price should be greater than 0.
   #- Invalid input type.
name  = input("Enter the name:")
try:
    if name.strip() == "":
        raise ValueError("Enter the value")
    
except ValueError as v:
    print(v)
no_of_tickets = int(input("Enter the no. of tickets:"))

try:
    if no_of_tickets <= 0:
        raise ValueError("invalid")
except:
    print("Enter more")
ticket_price = int(input("Enter the ticket price:"))
try:
    if ticket_price <= 0:
        raise ValueError("invalid input:")
except:
    print("Print valid price:")

total_cost = no_of_tickets * ticket_price
print("Enter the total cost:",total_cost)


