class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
#enqueue an element in the list
    def enqueue(self,new_node):
        if self.rear:
            self.rear.next = new_node
            self.rear = new_node
        else:
            self.front = self.rear = new_node
#dequeue
    def dequeue(self):
        if self.front is None:
            print("queue is empty:")
            return None
        temp = self.front
        data = temp.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        temp.next = None
        return data












        