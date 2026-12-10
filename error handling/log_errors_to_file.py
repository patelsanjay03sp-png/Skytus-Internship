import logging

# Configure logging
logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(levelname)s: %(message)s"
)

try:
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))

    result = a / b
    print("Result =", result)

except ValueError:
    logging.error("Invalid input! Please enter numbers.")

except ZeroDivisionError:
    logging.error("Division by zero is not allowed.")

except Exception as e:
    logging.error("Unexpected error: %s", e)