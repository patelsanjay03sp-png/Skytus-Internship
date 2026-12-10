try:
    file = open("sample.txt", "r")
    print(file.read())

except FileNotFoundError:
    print("Error: File not found.")

finally:
    print("Program execution completed.")