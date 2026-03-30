#Check if array is sorted or not
arr = [7,4,3,9,0,8]
is_sorted = True

for i in range(len(arr) - 1):
    if arr[i] > arr[i+1]:
     is_sorted = False
    break
print("sorted" if is_sorted else "Not Sorted")


arr = [1,2,3,4,5]
is_sorted = True

for i in range(len(arr) -1):
   if  arr[i] > arr[i+1]:
    is_sorted = False
    break 
print("sorted"if is_sorted else "Not sorted")