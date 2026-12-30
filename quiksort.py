def quik_sort(arr):
    if len(arr)<=1:
        return arr
    pivot = arr[-1]
    left = []
    right = []
    for i in arr[:-1]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)
    return quik_sort(left) + [pivot] +quik_sort(right)
arr = [56,32,24,52]
result = quik_sort(arr)
print("the sorted array:",result)
    