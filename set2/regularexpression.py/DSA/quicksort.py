def quik_sort(num):
    if len(num)<=1:
        return num
    pivot = num[-1]
    left = []
    right = []
    for i in num[:-1]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)
    return quik_sort(left)+[pivot]+(right)
num=[34,56,76,88,89,67,56]
result = quik_sort(num)
print(result)