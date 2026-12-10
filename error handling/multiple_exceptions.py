try:
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))

    result = a / b
    print("Result =", result)

except ValueError:
    print("Error: Please enter valid integer.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except Exception:
    print("An unexpected error occurred.")