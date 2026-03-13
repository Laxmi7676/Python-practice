'''
a = int(input("Enter the number"))
b = int(input("enter the number"))

print("both number is greater than 10:", a < 10 and b < 10)

print("atleast one number is greater than 5:", a < 5 or  b < 10)

print("first nor is not greater than second:", not (a<b))
'''

'''

age = int(input("enter the age :"))
if age >= 18:
    print("your adult")
else:
    print("your minor")
    '''
'''
text = input("enter the string: ")
print ("contains letter 'a':", 'a' in text )
print("does not contain 'python':", 'python' not in text)

'''
'''
x = int(input("enter the first integer  :"))
y = int(input("enter the second integer :"))


print("Bitwise AND:", x & y)
print("Bitwise OR:", x | y)
print("Bitwise XOR:", x ^ y)
print("Left Shift x by 1:", 10
      x << 1)
print("Right Shift y by 1:", y >> 1)
'''

my_list = [ "laxmi", "vidya", "appaji", "mummy" ]
print(my_list)
print(my_list[1])
print(my_list[-1])
my_list.append ("girju")
print(my_list)

my_list.insert(0,"shivappa")
print(my_list)
print(len(my_list))
print(sorted(my_list))
      

tuple = ("apple","bananna", "orange")
print(tuple)

print(tuple[1])
print(tuple[0:2])

tuple_1 = (1, 2, 3, 4)
tuple_2 = (6,7,8,9)
combined_tuple = tuple_1 + tuple_2
print(combined_tuple)

repeted_tuple = (1, 2, 3)*3
print(repeted_tuple)
a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a <= b)
print(a >= b)

'''

x = 10
y = 20 
z = 30

print(x < y and y < z)
print(x == y or z <= y)
print(not(x > 10))


a = 5
b = 3

print("Bitwise of a & b:", a & b)
print("Bitwise of a | b:", a | b)
print("Bitwise of a ^ b:", a ^ b)
'''
karnataka_food = {
    "Bengaluru": "Bisi Bele Bath",
    "Mysuru": "Mysore Pak",
    "Mangaluru": "Neer Dosa"
}
print(karnataka_food.get ("Mysuru"))
print(karnataka_food.get ("Bengaluru"))

