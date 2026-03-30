arr = [10,20,4,7,8,5,3]
even = 0
odd = 0
for i in arr:
    if i%2 == 0:
        even += 1
    else:
        odd += 1

print("even_count:",even)
print("odd_count:",odd)
