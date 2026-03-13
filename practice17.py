with open("student.txt",'r') as file:
    for line in file:
        if "Error" in line:
         print(line.strip())

with open("app.txt","r") as file:
 text = file.read()
 lines = text.split("/n")
 words = lines.split()

print("lines:", len(lines))
print("words:",len(words))
print("characters:",len(text))

import time
with open("log.txt","r") as file:
   file.seek(0,2)
while True:
   line = file.readline()
   if not line:
      time.sleep(1)
      continue
      print(line.strip())


with open("logtxt","r" ) as file:
   text = file.read()
   lines = text.split("/n")
   words = lines.split()
print("length:", len(lines))
print("words:",len(words))
print("characters:",len(text))

with open("app.log","r") as file:
   file.seek(0,2)

while True:
   line = file.readlines()
   if not line :
     time.sleep(1)
     continue
     print(line.strip())


import shutil
total,used,free = shutil.disk_usage("/")
usage_percentage = (used / total)* 100
print(f"disk usage:{usage_percentage:.2f}%")

if use_percentage > 80:
 print("warning")   


import os
process = "python"

result = os.popen("tasklist" if os.name == "nt" else "ps -ef").read()
if process in result:
   print("process is running")
else:
   print("process not found")

import os
service = "nginx"
status = os.system(f"systemctl is - active{service}")

if status != 0:
 print("service is stopped.restarting...")
 os.system(f" systemctl start{service}")
else:
   print("service is running")


import shutile
import datetime
source = "data"
backup = "backup_" + datetime.datetime.now().strftime("%Y%m%d%H%M%S")
shutile.copy = (source,backup)
print("Backup created:", backup)

import os
host = "google.com"
response = os.system(f"ping -c 1,{host}")
if respnse == 0:
   print("server running sucessful")
else:
   print("server is not running")


import os
import time

folder = "logs"
days = 7
now = time.time()
for filename in os.listdir(folder):
   path = os.path.join(folder,name)
   if os.path.isfile(path):
      if now -os.path.getmtime(path) > days *86400:
         os.remove(path)
         print("Deleted:", filename) 


import os 
import time


folder = "logs"
days = 7
now = time.time()

for filename in os.listdir(folder):
   path = os.path.join(folder,name)
   if os.path.isfile(path):
      if now -os.path.getmtime(path) > days * 86400:
           os.remove(path)
           print("deleted:",filename)

import os
import time

folder = "logs"
days = 7
now = time.time()

if filename in os.listdir(folder):
   path = os.path.join(folder,name)
   if os.path.isfile(path):
      if now -os.path.getmtime(path) > days * 86400:
         os.remove(path)
         print("Deleted:", filename)


import os
import time 

folder = "logs"
days = 7
now = time.time()

if filename in os.listdir(folder):
   path = os.path.join(folder,name)
   if os.path.isfile(path):
      if now -os.path.getmtime(path) > days * 86400:
         os.remove(path)
         print("Deleted",filename)

      
import requests
url = "https://api.github.com"
response = request.get(url)


print("Status:", response.status_code)
print("Response:", response.text)

import boto3
ec2 = boto3.client('ec2') 
response = ec2.describe_instance()

for reservation in response['Reservations']:
   for instance in reservation['Instance']:
      print("Instance ID:",instance['InstanceId'])
      print("State:", instance['State']['Name'])
    
string =  "hello"
rev = " "

for ch in s:
   rev = ch + rev
print(rev)

nums = [1,2 ,3, 4, 2,1]
seen = set()
duplicate = set()

for n in nums:
   if n  in seen:
      duplicate.add(n)
   else:
      seen.add(n)
print("duplicates")



