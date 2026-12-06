choice = "Y"

while choice == "Y":
    raw = input("Enter an integer: ")
    try:
        inp = int(raw)
    except ValueError:
        print("You didn't enter an integer.")
        continue

    if inp < 0:
        print("You entered a negative number.")
    elif inp == 0:
        print("You entered zero.")
    elif inp == 1:
        print("You entered one (neither prime nor composite).")
    elif inp == 2:
        print("You entered a prime number.")
    elif inp % 2 == 0:
        print("You entered a composite number (even).")
    elif any(inp % d == 0 for d in range(3, int(inp ** 0.5) + 1, 2)):
        print("You entered a composite number.")
    else:
        print("You entered a prime number.")

    print(f"Your number was {inp}")

    choice = input("Enter y if you want to continue: ").strip().upper()
    if choice != "Y":
        choice = "N"