arr = [10,20,30,40]

largest = arr[0]
second = arr[0]

for i in arr:
    if i > largest:
        second = largest
        largest = i
    elif i > second & i != largest:
      second = i
print("Second Largest:", second)