try:
    n = int(input("Enter number of elements: "))
    lst = []

    for i in range(n):
        num = int(input("Enter number: "))

        if num < 0:
            raise ValueError("Negative numbers are not allowed")

        lst.append(num)

    print("List =", lst
          )

except ValueError as e:
    print("Exception:", e)