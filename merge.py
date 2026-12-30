def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid = len(arr)//2
    left_half=merge_sort(arr[:mid])
    right_half=merge_sort(arr[mid:])
    return merge(left_half,right_half)
def merge(left,right):
    i,j= 0,0
    result = []
    while i < len(left) and j < len(right):
        if  left[i] < right[j] :
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    while i < len(left):
        result.append(left[i])
        i+=1
    while j < len(right):
        result.append(right[j])
        j+=1
    return result
arr = [23,45,67,78,98,65,45,46]
sorted_array = merge_sort(arr)
print("sorted array is",sorted_array)

