import os

directory = "."

files = os.listdir(directory)

print("Files and Folders in Directory:")

for file in files:
    print(file)