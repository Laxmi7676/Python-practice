class Bankaac:
    def __init__(self,accno,name,balance=0):
        self.__accno = accno
        self.__name = name
        self.__balance = balance
    
    def deposite(self,amount):
        if amount > 0:
         self.__balance += amount
         print(f"deposited {amount}")
        else:
           print("invalid amount")

    def withdraw(self,amount):
       if amount < self.__balance:
          self.__balance -= amount
          print(f"withdraw{amount}")
       else:
          print("Insufficient Balance")
    def get_balance(self):
        return self.__balance
    
class savingacc(Bankaac):
   def __init__(self,accno,name,balance=0,interest_rate=0.04):
      super().__init__(accno,name,balance)
      self.interest_rate = interest_rate


   def add_interest(self):
       interest = self.get_balance() * self.interest_rate
       self.deposite(interest)
       print("interest added")

class currentacc(Bankaac):
   def __init__(self,accno,name,balance=0,overdraft_limit=5000):
       super().__init__(accno,name,balance)
       self.overdraft_limit = overdraft_limit
   def withdraw(self,amount):
      if amount <= self.get_balance() + self.overdraft_limit:
         new_balance = self.get_balance() - amount
         print(f"withdraw {amount} (overdraft allowed)")
      else:
            print("overdraft limit exceeded")


s1 = savingacc(101, "Laxmi", 10000)
c1 = currentacc(201, "Ravi", 5000)

s1.deposite(2000)
s1.add_interest()
print("Savings Balance:", s1.get_balance())

c1.withdraw(8000)
print("Current Balance:", c1.get_balance())


from datetime import datetime, timedelta
class Book:
   def __init__(self,book_id,title,author):
      self.book_id = book_id
      self.title = title
      self.author = author
      self.is_available = True
class user:
   def __init__(self,user_id,name):
      self.user_id = user_id
      self.name = name
      self.borrowed_books = []


class Loan:
   PENALTY_PER_DAY = 5
   def __init__(self,book,user,due_days=7):
      self.book = book
      self.user = user
      self.issue_date = datetime.now()
      self.due_date = self.issue_date + timedelta(days=due_days)
      self.return_date = None

   def return_book(self):
      self.return_date = datetime.now()
   def calculate_penalty(self):
      if self.return_date and self.return_date > self.due_date:
         late_days = (self.return_date - self.due_date).days
         return late_days * self.PENALTY_PER_DAY
      return 0
   
class Library:
   def __init__(self):
      self.books = {}
      self.users = {}
      self.loans = []

   def add_book(self,book):
      self.books[book.book_id] = book
   def add_user(self,user):
      self.users[user.user_id] = user
   def view_available_books(self):
      print("\nAvailable Books:")
      for book in self.books.values():
         if book.is_available:
            print("F{book.book_id} - {book.title} by {book.author}")
   
   def borrow_book(self, user_id, book_id):
      if user_id not in self.users or book_id not in self.books:
         print("invalid user or bookID")
         return 

      user = self.users[user_id]
      book = self.books[book_id]

      if not book.is_available:
         print("BOOK is already borrowed")
         return
      
      loan = Loan(book,user)
      self.loans.append(loan)

      book.is_available = False
      user.borrowed_books.append(book)

      print(f"{user.name} borrowed '{book.title}'. Due on {loan.due_date.date()}")
   def return_book(self,user_id,book_id):
          for loan in self.loans:
            if (loan.user.user_id == user_id and
                loan.book.book_id == book_id and
                loan.return_date is None):

                loan.return_book()
                penalty = loan.calculate_penalty()

                loan.book.is_available = True
                loan.user.borrowed_books.remove(loan.book)

                print(f"Book returned. Penalty: ₹{penalty}")
                return

          print("No active loan found.")
   
library = Library()

# Add books
library.add_book(Book(1, "Python Basics", "John Doe"))
library.add_book(Book(2, "OOP Concepts", "Jane Smith"))

# Add users
library.add_user(user(101, "Laxmi"))
library.add_user(user(102, "Ravi"))

# Operations
library.view_available_books()
library.borrow_book(101, 1)
library.view_available_books()
library.return_book(101, 1)
library.view_available_books()


from datetime import datetime

class Doctor:
   def __init__(self,doc_id,name,specialty):
      self.doc_id = doc_id
      self.name = name
      self.specialty = specialty

class Patients:
   def __init__(self,pat_id,name,ailment):
      self.pat_id = pat_id
      self.name = name
      self.ailment = ailment

class Appointment:
   def __init__(self,doc_id,pat_id,date_time):
      self.doc_id = doc_id
      self.pat_id = pat_id
      self.date_time = date_time


class Hospital:
   def __init__(self):
      self.doctors= {}
      self.patients = {}
      self.appointments = []

   def add_doctor(self,doctor):
      self.doctors[doctor.doc_id] = doctor

   def add_patient(self,patient):
      self.patients[patient.pat_id] = patient

   def book_appointment(self,doc_id,pat_id,date_time):
      if doc_id  not in self.doctors:
        print("Doctor not found")
        return
      
      if pat_id not in self.patients:
         print("patients is not found")
         return
      
      doctor = self.doctors[doc_id]
      patient = self.patients[pat_id]
      
      for appointment in self.appointments:
             if appointment.doc_id == doc_id and appointment.date_time == date_time:
                print("Doctor already has an appointment at this time.")
                return
      
      new_appointment = Appointment(doctor,patient,date_time)
      self.appointments.append(new_appointment)


   def view_doctor_schedule(self, doctor_id):
        if doctor_id not in self.doctors:
            print("Doctor not found")
            return

        print(f"\nSchedule for Dr.{self.doctors[doctor_id].name}:")
        for appointment in self.appointments:
            if appointment.doc_id == doctor_id:
                print(f"{appointment.date_time} - Patient: {appointment.patient.name}")

# ------------------ Demo ------------------
hospital = Hospital()

# Add doctors
hospital.add_doctor(Doctor(1, "Smith", "Cardiologist"))
hospital.add_doctor(Doctor(2, "John", "Neurologist"))

# Add patients
hospital.add_patient(Patients(101, "Laxmi", "Heart Pain"))
hospital.add_patient(Patients(102, "Ravi", "Headache"))

# Book appointments
time1 = datetime(2026, 2, 5, 10, 0)
time2 = datetime(2026, 2, 5, 10, 0)

hospital.book_appointment(1, 101, time1)
hospital.book_appointment(1, 102, time2)  # should reject (double booking)

# View schedule
hospital.view_doctor_schedule(1)












      
   


    