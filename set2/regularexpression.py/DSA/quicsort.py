class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if data < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left

            elif data > current.data:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

            else:
                print("Duplicate values not allowed")
                return

    # Search
    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.data:
                return True
            elif key < current.data:
                current = current.left
            else:
                current = current.right

        return False

    # Inorder Traversal
    def inorder(self, node):
        if node is None:
            return

        self.inorder(node.left)
        print(node.data, end=" ")
        self.inorder(node.right)

    # Minimum Value
    def min(self, node):
        if node is None:
            return None

        while node.left is not None:
            node = node.left

        return node

    # Maximum Value
    def max(self, node):
        if node is None:
            return None

        while node.right is not None:
            node = node.right

        return node


# Main Program
c = BST()

values = [23, 45, 76, 87]

for i in values:
    c.insert(i)

# Search
key = int(input("Enter element to search: "))

if c.search(key):
    print("Element found")
else:
    print("Element not found")

# Inorder Traversal
print("Inorder Traversal:", end=" ")
c.inorder(c.root)

# Minimum Value
minimum = c.min(c.root)

if minimum is not None:
    print("\nMinimum Value:", minimum.data)

# Maximum Value
maximum = c.max(c.root)

if maximum is not None:
    print("Maximum Value:", maximum.data)