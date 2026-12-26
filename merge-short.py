def mer_sort(arr):
   if len(arr)<=1:
      return arr
   mid = len(arr)//2
   left_half = mer_sort(arr[:mid])
   right_half = mer_sort(arr[mid:])
   return mer_sort(left_half,right_half)
def merge(left,right):
   i , j = 0 , 0
   result = []
   while i < left[i] and j < right[j]:
      if left[i]<right[j]:
         result.append(left[i])
         i+=1
      else:
         result.append(right[j])
         j+=1
   while i < left[i]:
      result.append(left[i])
   while j < right[j]:
            result.append(right[j])
            j+=1
            return result
            
   

      