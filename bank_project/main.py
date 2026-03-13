import json
import os

class BankAcc:
 def __init__ (self,name,pin,balance=0):
  self.name = name
  self.pin = pin
  self.balance = balance

def deposite(self,amount):
 self.amount += amount
 print("deposite sucessfull")

def withdrawl(self,amount):
  if amount > self.balance:
   print("Insufficient balance")
  else:
   self.amount -= amount
   print("Withdrawl Sucessfull")

def check_balance(self):
 print(f"Available Balance: {self.balance}")

bank = BankAcc("laxmi", 123, 10000)
