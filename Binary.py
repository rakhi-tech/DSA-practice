arr = [20,40,50,60,70,80]
key = int(input("Enter the element to find:"))
found = False
low = 0
high = len(arr)-1
while low<= high:
    mid = low + high //2
    if arr[mid]<= key:
        print("element is found:",mid + 1)
        found = True 
        break
    elif arr[mid] < key:
        low=mid+1
    else:
        high = mid -1
if found == False:
    print("element not found")


