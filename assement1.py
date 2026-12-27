num = [23,34,56,78,67,56]
key = int(input("Enter the key:"))
for i in num:
    if i == key:
        print("NUmber is found:")
        break
    print("Number not found:")