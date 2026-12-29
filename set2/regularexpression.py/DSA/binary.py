numbers = [10,20,30,40,50,60]

low = 0
high = len(numbers) - 1
key = int(input("Enter the key to found"))
found = False
while low < high:
    mid = low+high//2
    if numbers[mid] == key:
        print("Element is found")
        found = True
        break

    elif numbers[mid] <= key:
        low = mid +1
    else:
        high = mid - 1
if found == False:
    print("value not found")




