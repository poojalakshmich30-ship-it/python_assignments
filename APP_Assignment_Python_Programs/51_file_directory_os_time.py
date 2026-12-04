# Demonstrate directories, file writing, file size and timestamps.
import os
import time

root = "task1"
nested = os.path.join(root, "task2", "task3")
os.makedirs(nested, exist_ok=True)
print("Current directory:", os.getcwd())

file_path = os.path.join(root, "sample.py")
with open(file_path, "w") as file:
    file.write('print("Hello from sample.py")\n')

print("Directory exists:", os.path.isdir(root))
total_size = 0
for folder, subfolders, filenames in os.walk(root):
    for filename in filenames:
        path = os.path.join(folder, filename)
        total_size += os.path.getsize(path)
print("Total file size:", total_size, "bytes")

access_time = os.path.getatime(file_path)
modified_time = os.path.getmtime(file_path)
print("Last access:", time.ctime(access_time))
print("Last modified:", time.ctime(modified_time))
print("Directory contents:", os.listdir(root))
