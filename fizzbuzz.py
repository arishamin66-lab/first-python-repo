
choice = "Y"

while choice == "Y":
    inp = input("Enter any positive digit ")
    try:
        inp = int(inp)
    except ValueError:
        print("You didnt entered an integer")
        continue
        
    if inp < 1 and inp != 0:
        print("You didnt entered a positive number")
        continue
    elif inp == 0:
        print("You entered zero")
        continue

    if inp % 15 == 0:
        print("FizzBuzz")
    elif inp % 3 == 0:
        print("Fizz")
    elif inp % 5 == 0:
        print("Buzz")
    else:
        print(f"{inp}")

    choice = input("Enter y if you want to continue: ")
    if choice.upper().strip() == "Y":
        choice = "Y"
    elif choice.upper().strip() != "Y":
        choice = "N"

