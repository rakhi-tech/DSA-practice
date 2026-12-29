arr = [23,45,67,87,56,786,75]
n = len(arr)
for i in range(n):
    for j in range(0,i-n-1):
        if arr[j]<arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print("sorted array:",arr)