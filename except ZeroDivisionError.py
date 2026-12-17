try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))




    result = a / b
    print("Division =", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")