import math

choice = "Y"

while choice == "Y":
    raw = input("Enter your total marks between 1 and 100: ").strip()
    try:
        inp = float(raw)
    except ValueError:
        print("You didn't enter a valid number.")
        continue

    if not math.isfinite(inp):
        print("Please enter a finite number between 1 and 100.")
        continue
    elif inp == 0:
        print("You entered zero.")
        continue
    elif inp < 0:
        print("You didn't enter a positive number.")
        continue
    elif inp < 1:
        print("Marks must be at least 1.")
        continue
    elif inp > 100:
        print("You entered a number higher than 100.")
        continue

    if inp >= 90.0:
        print("Your grade is A")
    elif inp >= 80.0:
        print("Your grade is B")
    elif inp >= 70.0:
        print("Your grade is C")
    elif inp >= 60.0:
        print("Your grade is D")
    else:
        print("Your grade is F")

    choice = input("Enter Y if you want to continue: ").strip().upper()