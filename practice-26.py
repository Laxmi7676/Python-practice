arr = [10,20,20,30,30,40,40,50]
freq = {}

for i in arr:
 if i in freq:
    freq[i] += 1
 else:
    freq[i] = 1

print("total frequency of numbers:",freq)
        