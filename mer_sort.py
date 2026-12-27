def merge_sort(arr):
    if len(arr) <=1:
        return arr
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half=merge_sort(arr[mid:])
    return merge(left_half,right_half)
def merge(left,right):
    i,j = 0,0
    result = []
    while i < left[i] and j < right[j]:
        if left[i] < right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
    while i < left[i]:
        result.append(left[i])
    while j < right[j]:
        result.append(right[j])
        return result
arr = [23,45,65,65,89,87]
sorted_array =merge_sort(arr)
print("sorted array",sorted_array)



        