choice = "Y"

while choice == "Y":
    user_input = input("Enter a positive integer (up to 5 digits): ").strip()
    try:
        inp = int(user_input)
    except ValueError:
        print("You didn't enter an integer.")
        continue

    if inp < 0:
        print("You didn't enter a positive number.")
        continue
    elif inp == 0:
        print("You entered zero.")
        continue
    elif inp > 99999:
        print("You entered a number larger than 5 digits.")
        continue

    total = 0
    temp = inp
    while temp > 0:
        total += temp % 10
        temp //= 10

    print(f"Sum of digits: {total}")

    choice = input("Enter Y if you want to continue: ").strip().upper()