class InvalidEmailError(Exception):
    pass

try:
    email = input("Enter your email address: ")

    if "@" not in email or "." not in email:
        raise InvalidEmailError("Invalid email format!")

    print("Email is valid.")

except InvalidEmailError as e:
    print("Error:", e)