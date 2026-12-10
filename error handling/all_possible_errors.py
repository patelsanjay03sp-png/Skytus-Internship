try:
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))

    result = a / b
    print("Division =", result)

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except TypeError:
    print("Error: Invalid data type.")

except Exception as e:
    print("Unexpected error:", e)

finally:
    print("Program execution completed.")