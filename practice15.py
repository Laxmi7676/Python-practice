import math
print(math.sqrt(25))

import greeting
greeting.namasakara("Laxmi")
greeting.goodbye("vidya")

import math
num = 25
result = math.sqrt(num)
print(f"square root of ",num,"is",result)

import math as m
radius = 7
area = m.pi*radius*radius

print(f"area of circle",area)

from math import factorial 

num = 5
result = factorial(num)
print(f"factorial of number",result)

import math
num = 16

print(f"sqrt of number is",math.sqrt(num))
print(f"power of number is",math.pow(2,3))
print(f"value of number is",math.pi)

import random
print(f"Random numbers (1-10):",random.randint(1,10))

from datetime import datetime
now = datetime.now()
print("currenrt time and date",now)

print("Year:", now.year)
print("Month:", now.month)


##import os
##print("current working directory",os.getcwd())
##os.mkdir("test1_folder")
###print("file created sucessfully")


import sys
print("python version",sys.version)
print("cmnd-line argument",sys.argv)

import json

family = {"name":"laxmi","age":"22"}
json_data = json.dumps(family)
print(f"json_data:",json_data)


n = int(input("enter the factorial number:"))
fact = 1
for i in range(1,n+1):
    fact = fact * i
print("Factorial:", fact)

n = 7
is_prime = True

if n <= 1:
  is_prime = False
else:
   for i in range(2,n):
      if n % i == 0:
         is_prime = False
         break
if is_prime:
  print("nor is prime")
else:
   print("nor is not prime")


n = 121
temp = n                                                                                                                                                                                                                                                                                                                                                                                                               
rev = 0

while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

if temp == rev:
    print("Palindrome")
else:
    print("Not a palindrome")









         


