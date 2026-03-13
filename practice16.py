import shutil


THRESHOLD = 90

def check_disk_usage(path="/"):
    total,used,free, = shutil.disk_usage(path)

    total_gb = total / (1024 ** 3)
    used_gb = used / (1024 ** 3)
    free_gb  =  free / (1024 ** 3)

    usage_percentage = (used / total) * 100
    print(f" Total: {total_gb:.2f}GB")
    print(f" free: {free_gb:.2f}GB")
    print(f" used:{used_gb:.2f} GB")
    print(f"Usage: {usage_percentage:.2f}%")


    if usage_percentage > THRESHOLD:
        print("WARNING: Disk usage exceeded threshold!")
check_disk_usage()


import os
import shutil
import time 

source_dir = "C:\\Users\\laksh\\Desktop\\logs"
backup_dir = "C:\\Users\\laksh\\Desktop\\backup_logs"

old_days = 7
seconds_old = old_days * 24 * 60 * 60

def backup_cleanup():
    current_time = time.time()
    if not os.path.exists(backup_dir):
     os.makedirs(backup_dir)

    for filename in os.listdir(source_dir):
        source_file = os.path.join(source_dir,filename)
        if os.path.isfile(source_file):

           backup_file = os.path.join(backup_dir,filename)
           shutil.copy2(source_file, backup_file)
           print(f"Backed up: {filename}")
           file_mtime = os.path.getmtime(source_file)
           file_age = current_time - file_mtime

           if file_age > seconds_old:
            os.remove(source_file)
            print(f"Deleted old log: {filename}")

if __name__ == "__main__":
    backup_cleanup()



