'''
available_seats = 10
while available_seats > 0:
    print( f"{available_seats} seats available.")
    booking = input("Do you want book seats? (yes/no): ").lower()
    if booking == "yes":
       available_seats -= 1
       print("booking conformed")
    else:
       print("booking is not conformed")
    
print("all seats are booked")
'''
'''
count = 1
while count <= 10:
   if count %2 !=0:
      print(count)
   count += 1
'''

count = 10
while count >=1:
    print(count)
    count -= 1
print("HAPPY NEW YEAR")


l =[1,23,45,16,10]
total = 0

for num in  l:
  total = total + num
print(total)

l = [1,2,3,4,5,]
dl = []

for num in l:
 dl.append(num*2)
 print(dl)
  

dict_marks = {"laxmi":90,"vidya":40,"vikas":30,"manu":100}
for dict, marks in dict_marks.items():
  print(f"{dict}----{marks}")


students = ["laxmi","vidya","vikas","manu"]
marks = [20,40,60,80]

students_marks = {} 
for i in range(len(students)):
   students_marks[students[i]] = marks[i]
print(students_marks)

numbers = [1,2,3,4,5]
total = 0
for num in numbers:
  total += num
print(total)

numbers = [2,4,6,8,10]
dl = []
for num in numbers:
 dl.append(num*2)
print(dl)

foods = ["idli","dosa","upma","roti"]
for food in foods:
  print(food)

students_marks = {"anand":85,"leela":40,"veda":30,"vidya":60}
for student, marks in students_marks.items():
  print(f"{student} scored {marks}")

numbers = [1,2,3,4,5]
squares = [num**2 for num in numbers]
print(squares)

numbers = [1,2,3,4,5,6]
even_numbers = [num for num in numbers if num%2==0]
print(even_numbers)

city_names = ["hubbali","gadag","Bengaluru"]
upper_case = [city.upper() for city in city_names]
print(upper_case)


numbers = [1,2,3,4,5]
squ_numbers = {num: num*2 for num in numbers}
print(squ_numbers)


city_population = {
  "Bengaluru": 84,
  "Mysore": 78,
  "Hubbali": 90,
  "Gadag": 87
}
large_cities = {city: population for city, population in city_population.items() if population > 10}
print(large_cities)

sentence = "I Love Python Coding"
words = sentence.split()
print(words)

fruit = "apple,bananna,mango"
data = fruit.split(",")
print(data)



sentence = "python is easy to learn"
words = sentence.split(" ", 2)
print(words)

items = {"laptop":40,"phone":5000,"remote":100}
total=0
for item in items:
  total = total + items[item]
print(total)


kannada_foods = ["chapati","idli","vada","roti"]
new_foods = [food .upper() for food in kannada_foods]
print(new_foods)


def greet():
  print ("Hello Laxmi,How are you!")

greet()

def greet_user(name):
  print(f" hello {name} !welcome to the python course")
greet_user("anand")


def married(boy, girl):
  print(f"{boy} married {girl}")
  print(f"boy is {boy}")
  print(f"girl is {girl}")
married("chandan","chandana")

def add(a,b):
  return a+b
result = add(10,20)
print(result)


  
class laptop:
  def __init__(self, brand, version):
   self.brand = brand
   self.version = version
  def working(self):
   print(f"laptop :{self.brand} {self.version}")

d = laptop("lenovo", 4)
c = laptop("hp", 3)
d.working()
c.working()


class car:
  def __init__(self,brand,year):
    self.brand = brand
    self.year = year
  def display_info(self):
    print(f"car:{self.brand} and {self.year}")
  
my_car = car("audi",2026)
my_car.display_info()

class person:
  def __init__(self,name,age):
    self.name = name
    self.age = age
  def introduce_ur(self):
    print(f"my name is{self.name} my age is {self.age}")

introduction = person("laxmi",22)
introduction.introduce_ur()


class laptop:
  def __init__(self,brand,price):
    self.brand = brand
    self.price = price
  def laptop_info(self):
    print(f"laptop: {self.brand} ${self.price}")
  
information = laptop("lenovo",60)
information1 = laptop("HP",40)

information.laptop_info()
information1.laptop_info()



class book:
  def __init__(self,sub,author="Unknown"):
    self.sub = sub
    self.author = author
  def show_book(self):
    print(f"book:{self.sub} {self.author}")
  
book_information = book("python","laxmi")
book_information1 = book("chem")
book_information.show_book()
book_information1.show_book()

class movie:
  def __init__(self,title,rating):
    self.title = title
    self.rating = rating
  def movie_info(self):
    print(f"{self.title} is best movie, it has rating of {self.rating}")
  
review = movie("kantara-1",10)
review.movie_info()

class employee:
  def __init__(self,name,salary=30000):
    self.name = name
    self.salary = salary
  def emp_details(self):
    print(f"employee {self.name} salary is {self.salary}")

emp_info = employee("laxmi",25000)
emp_info = employee("vidya")
emp_info.emp_details()


class ATM:
  def __init__(self,balance):
    self.__balance = balance
  def deposite(self, amount):
    self.__balance += amount
    print(f"{amount} is deposited sucessfully!: new amount {self.__balance}")
  def withdrawl(self,amount):
    self.__balance -= amount
    print(f"{amount} withdrawl is sucessfull!")

atm = ATM(1000)
atm.deposite(500)
atm.withdrawl(300 )
 

class user:
  def __init__(self,username,password):
    self.username = username
    self.__password = password
  def get_username(self):
    return self.username
  def check_password(self,password):
    return password == self.__password
u = user("Laxmi","pass1234")
print(u.get_username())
print(u.check_password("wrong password"))
print(u.check_password("pass1234"))


class car:
  def start_engine(self):
    print("engine started")
  def accelarate(self):
    print("car accelarating")
  def brake(self):
    print("car brake")

b = car()
b.start_engine()
b.accelarate()
b.brake()

class database:
  def __init__(self):
    self.__storage = {}
  def store_data(self,key,value):
    self.__storage[key] = value
    print(f"Data saved for key")
  def get_data(self,key):
    return self.__storage.get(key, "no data found")
  
db = database()
db.store_data("user_1",{"name":"Laxmi", "salary": 20000})
print(db.get_data("user_1"))


class bankacc:
  def __init__(self,acc_num,balance):
    self.__acc_num = acc_num
    self.__balance = balance
  def check_balance(self):
    return self.__balance
  def deposite(self,amount):
    self.__balance += amount
    print(f"Deposited amount {amount},new balance {self.__balance}")
  def withdraw(self,amount):
    self.__balance -= amount
    print(f"withdraw amount is {amount},new balance{self.__balance}")

BA = bankacc(12345,20000)
print(BA.check_balance())
BA.deposite(4000)
BA.withdraw(2000)
    
    
  
BA = bankacc(1234,20000)
BA.check_balance()

class phone:
  def call_contact(self,contact_name):
    self.__conn_ntwrk()
    self.__dial()
    print("calling the contact")
  def take_photo(self):
    self.__open_camera()
    self.__process_image()
    print("taking photo")


  def __conn_ntwrk(self):
        pass

  def __dial(self):
        pass

  def __open_camera(self):
        pass

  def __process_image(self):
        pass
ph = phone()
ph.call_contact("laxmi")
ph.take_photo()

class student:
  def __init__(self,name,marks):
    self.name = name
    self.__marks = marks
  def view_marks(self):
    return self.__marks
  def add_extra_marks(self,marks):
    self.__marks += marks
    print(f"Added marks {marks}, new total {self.__marks}")

st = student("laxmi",90)
print(st.view_marks())
st.add_extra_marks(5)

class employee:
  def __init__(self,name,salary,tax_rate):
    self.name = name
    self.__salary = salary
    self.__tax_rate = tax_rate
  def view_net_salary(self):
    tax_amount = (self.__salary * self.__tax_rate)/100
    net_salary =  (self.__salary - tax_amount)
    return net_salary
  def update_salary(self,amount):
    if amount > 0:
      self.__salary += amount
      print(f"{amount},{self.__salary}")
    else:
       print("Invalid salary amount")

  def update_tax_rate(self,rate):
    if 0 <= rate <= 30:
      self.__tax_rate += rate
      print(f"{self.__tax_rate}%")
    else:
       print("Tax rate must be between 0 and 30")


ep = employee("laxmi",45000,2)
print(ep.view_net_salary())
ep.update_salary(20000)
ep.update_tax_rate(4)

class upi_app:
  def __init__(self,uname,pin,balance):
    self.uname = uname
    self.__pin = pin
    self.__balance = balance
  def check_balance(self,pin):
    if pin == self.__pin:
      return self.__balance
      print("{self.__balance}")
    else:
      return("invalid password!")
    
  def add_money(self,pin,amount):
        if pin == self.__pin and  amount > 0 :
            self.__balance += amount
            print(f"Money added. New balance: {self.__balance}")
        else:
          print("invalid password! & insufficient balance")
  def send_money(self,pin,amount):
    if pin != self.__pin:
      print("invalid pin")
    if amount > self.__balance:
      print("insuffucient balance")
    else:
      self.__balance -= amount
      print(f"sent {amount}, {self.__balance} remaining balance")

up = upi_app("laxmi",1234,20000)
up.check_balance(1234)
up.add_money(1234,30000)
up.send_money(1234,1000)

class animal:
  def sound(self):
    pass
class Dog(animal):
  def sound(self):
    print("barking")
class Cat(animal):
  def sound(self):
    print("meow")

dog = Dog()
dog.sound()

cat = Cat()
cat.sound()

class employee:
  def calculate_salary(self):
    pass
class fulltimeemployee(employee):
  def calculate_salary(self):
    print("fulltime employee salary is calculated")
class parttimeemployee(employee):
  def calculate_salary(self):
    print("part time salary of the employee is")



emp1 = fulltimeemployee()
emp1.calculate_salary()

emp2 = parttimeemployee()
emp2.calculate_salary()

class shape:
  def area(self):
    pass
class circle(shape):
  def area (self):
    print("Area of circle is calculated")
class Rectangular(shape):
  def area (self):
    print("Area of Rectangular is calculated")

c1 = circle()
c1.area()

c2 = Rectangular()
c2.area()


class Family:
  def __init__(self,surname):
    self.surname = surname
class child(Family):
  def __init__(self,surname,name):
    super().__init__(surname)
    self.name = name


c = child("Laxmi","gouda")
print(f"{c.name} ,{c.surname}")

class vehicle():
  def start(self):
    print("vehicle started ")
class Bike(vehicle):
  def ride(self):
    print("Bike started")
  
B = Bike()
B.start()
B.ride()

class person:
  def speak(self):
    print("person is speaking")

class student(person):
    def study(self):
     print("Student is studying")

s = student()
s.speak()
s.study()

class Animal():
  def sound(self):
    print("Animal is making sound")

class Dog(Animal):
  def sound(self):
   print(" Dog is barking")

D = Dog()
D.sound()







              
  
    
    

  


  
    
