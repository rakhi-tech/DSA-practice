arr = [10,20,30,40,50,60]
key = int(input("Enter the number of elements:"))
low = 0
high = len(arr)-1
found = False
while low<=high:
    mid = low+high //2
    if arr[mid] == key:
        print("Element is found,",mid)
        found = True
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high =mid -1
if found == False:
    print("element not found:")

        
