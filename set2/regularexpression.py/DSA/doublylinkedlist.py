class Node:
    def __init__(self,S_rollno,name,marks):
        self.s_rollno = self.s_rollno
        self.name = self.name
        self.marks = marks
        self.next = None
class SLL:
    def __init__(self):
        self.head = None
    def append(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp=temp.next
        temp.next = new_node
