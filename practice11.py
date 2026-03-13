class Bankacc:
    def __init__(self,balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance
    def set_balance(self,balance):
        if balance > 0:
         self.__balance = balance
        else:
           print("balance is not sufficient")

BA = Bankacc(2000)

print("Balance:", BA.get_balance())
BA.set_balance(4000)
print("updated balance:",BA.get_balance())

class calc:
   def multi(self,a,b,c=1):
      return a*b*c

cl = calc()
print(cl.multi(2,4))
print(cl.multi(2,4,2))

class students_marks:
   def __init__(self,marks):
      self.__marks = marks
   def get_marks(self):
      return self.__marks
   def set_marks(self,marks):
     if 0 < marks < 100:
         self.__marks = marks
     else:
        print("the marks is greater than the total marks")
      
sm = students_marks(30)
print("students_marks:",sm.get_marks())
sm.set_marks(45)
print("updated student_marks:",sm.get_marks())

class emp_salary:
   def __init__(self,salary):
      self.__salary = salary
   def get_salary(self):
      return self.__salary
   def set_salary(self,salary):
      if salary >= 15000:
         self.__salary = salary
      else:
         print("salary is less than minimum salary")

emp = emp_salary(18000)
print("current_salary:",emp.get_salary())
emp.set_salary(20000)
print("updated_salary:",emp.get_salary())

class mobile_Bat_per:
   def __init__(self,battery):
      self.__battery = battery
   def get__battery(self):
      return self.__battery
   def set__battery(self,battery):
      if 0 < battery < 100:
         self.__battery = battery
      else:
         print("the battery level is low")

mbp = mobile_Bat_per(45)
print("current_battery_level:",mbp.get__battery())
mbp.set__battery(60)
print("updated level:",mbp.get__battery())
      

class Area:
    def calculate(self, side, length=None, breadth=None):
        # Square
        if length is None and breadth is None:
            return side * side
        else:
        # Rectangle
          return length * breadth


a = Area()

print(a.calculate(10))        # Square
print(a.calculate(0, 2, 3))   # Rectangle

class printer:
   def print_msg(self,msg,name=""):
      if name:
         print(f"{msg}.,{name}")
      else:
         print(msg)      
print1 = printer()
print1.print_msg("heloo")
print1.print_msg("hello","laxmi")

class shape:
   def draw(self):
      print("drawing shape")
class child(shape):
   def draw(self):
      print("drawing circle")

sh = shape()
sh.draw()
ch = child()
ch.draw()

class Animal:
   def __init__(self,name):
      self.name = name
   def sound(self):
      print(f"{self.name} makes sound")
class dog(Animal):
   def __init__(self,name,breed):
      super().__init__(name)
      self.breed = breed
   def sound(self):
      super().sound()
      print(f"{self.name} barks")

# Usage
dg = dog("Buddy", "Labrador")
dg.sound()


from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass


class Manager(Employee):

    def __init__(self, hours, rate_per_hour):
        self.hours = hours
        self.rate_per_hour = rate_per_hour

    def calculate_salary(self):
        return self.hours * self.rate_per_hour


# Usage
mgr = Manager(160, 500)
print("Salary:", mgr.calculate_salary())

def menu():
   print("### Grocery store menu ###")
   print("1. Add items to their cart.")
   print("2. Remove items.")
   print("3. View the total price.")
   print("4. Exit")
cart = {}

while True:
   menu()
   choice = input("enter the choices between 1-4 :")
   if choice == '1':
    items = input("enter the item name:")
    try:
       price = float(input("enter the price of the item"))
       qty = int(input("enter the qnty of the item"))
    except ValueError:
            print("Invalid input! Enter numbers for price and quantity.")
            continue
    if items in cart:
           cart[item]["qty"] += qty
    else:
         cart[items] = {"price":price,"qty":qty}
         print(f"{items} added to cart.")
   elif choice == '2':
         item = input("Enter item name to remove: ")
         if item in cart:
           del cart[item]
           print(f"{items} removed from cart.")
         else:
           print("Item not found in cart.")
   elif choice == '3':
         if not cart:
            print("Cart is empty.")
         else:
            total = 0
            print("\nItems in Cart:")
            for items, details in cart.items():
                items_total = details["price"] * details["qty"]
                total += items_total
                print(f"{items} -> ₹{details['price']} x {details['qty']} = ₹{items_total}")
            print(f"Total Price: ₹{total}")
   elif choice == '4':
          print("Thank you for shopping! 🛍️")
          break

   else:
             print("Invalid choice. Please select a valid option.")


def menu():
   print("### Educational System: ###")
   print("1. Add student details..")
   print("2. Display student details.")
   
students = []
while True:
    menu()
    choice = int(input("enter the choices between 1-2:"))
    if choice ==  '1':
       name = input("enter the name of the student:")
       roll_no = input ("enter the eoll no of the student:")
       age = input("enter the age of the students:")
       students = {
            "name": name,
            "roll": roll,
            "course": course
        }
       students.append(student)
       print("Student details added successfully.")
    elif choice == '2':
     if not students:
        print("No students records found.")
     else:
       print("\n Students Details:")
       for s in students:
          print(f"Name: {s['name']}, Roll: {s['roll']}, Course: {s['course']}")
    elif choice == '3':
      print("Exiting Educational System. Goodbye!")
      break 

else:
        print("Invalid choice. Please select a valid option.")

    
    







