#inked List
#A supermarket maintains product information using a singly linked list.
#  Each node contains Product ID, Product Name, Quantity, and Price.
#Requirements:
#1.	Add a new product.
#2.	Search for a product using Product ID.
#3.	Update product quantity.
#4.	Delete a product that is discontinued.
#5.	Display all products.
#6.	Find the product with the highest price.
#7.	Display products whose quantity is below a specified limit.
class Node:
    def __init__(self,P_id,P_name,qty,Price):
        self.P_id = P_id
        self.p_name = P_name
        self.qty = qty
        self.Price = Price
        self.next = None
class SLL():
    def __init__(self):
        self.head = None
    def append(self,P_id,P_name,qty,Price):
        new_node = Node(P_id,P_name,qty,Price)
        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp=temp.next
        temp.next = new_node
        print("product added successfully")
    def search(self,P_id):
        temp = self.head
        while temp is not None:
            if P_id == temp.P_id:
                print("product is found",temp.P_id,temp.p_name,temp.qty,temp.next)
                return
            temp=temp.next
            print("Product not found")
    def update(self,P_id,qty):  
        temp = self.head
        while temp:
            if P_id == temp.P_id:
                temp.qty = qty
                print("Quantity updated")
                return
            temp=temp.next
            print("product not found:")
    def display(self):
        temp=self.head
        while temp:
            print(temp.P_id,temp.p_name,temp.qty,temp.next)
            temp = temp.next
        print("None")
    def delete(self,P_id):
        temp = self.head
        prev = None
        while temp is not None:
            if temp.P_id == P_id:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                print("product deleted!")
                return
            prev = temp
            temp=temp.next
        print("Product not found!")
l=SLL()
l.append(1,"laptop",4,8000)
l.append(2,"Mobile",4,7000)
print("Print all products")
l.display()
l.update(2,5)
l.search(3)


            
            

        