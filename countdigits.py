num = int(input("Enter the number:"))
count =0
while num  > 0:
    digit = num % 10
    count += 1
    num //= 10
print("Total number of digits:",count)