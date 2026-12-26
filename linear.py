arr = []
n = int(input("Enter the number of Elemets:"))
found = False
for i in range(n):
    num = int(input("Enter the elements:"))
    arr.append(num)
key = int(input("Enter the key to search:"))
for i in range(n):
    if arr[i] == key:
        print("Element is found at this position",i+1)
        found = True
if found == False:
    print("Element not found")