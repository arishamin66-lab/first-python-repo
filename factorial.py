n = input("Enter any positive number: ")
a = 1
try:
    n = int(n)
    if n < 0:
       print("IT is a negative number")
    elif n == 0:
       print("1")
    else:
        for i in range(n, 0 , -1):
            a *= i
        print(a)
except ValueError:
    print("It was not a number")
