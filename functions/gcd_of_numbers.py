def gcd_of_numbers(a, b):
    while b:
        a, b = b, a % b
    return a

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
gcd = gcd_of_numbers(num1, num2)
print("The GCD of", num1, "and", num2, "is", gcd)