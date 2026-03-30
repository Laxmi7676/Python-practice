arr = [1,2,2,3,4,5,5]
unique = []
for i in arr:
    if i not in unique:
     unique.append(i)
print("without duplicates:",unique)