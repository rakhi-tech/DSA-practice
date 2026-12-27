num = 3456
reverse = 0
while num > 0:
    for i in range(num):
        digit = i % 10
        reverse = digit + 1
    num //= 10
    print(reverse,end = "")