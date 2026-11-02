"""DAY 40 - Math Calculator"""

import math

while True:
    print("\n--- MATH CALCULATOR ---")
    print("1.Square root")
    print("2.Power")
    print("3.Round down")
    print("4.Round up")
    print("5.Circle area")
    print("6.Exit")
    choice = input("Choose: ")

    # square root
    if choice == "1":
        num = int(input("Enter number: "))
        if num < 0:
            print("No square root for this")
        else:
            print("Answer:", math.sqrt(num))

    # power
    elif choice == "2":
        base = int(input("Enter number: "))
        power = int(input("Enter power: "))
        ans = math.pow(base, power)
        print("Answer:", ans)

    # round down
    elif choice == "3":
        num = float(input("Enter number: "))
        print("Answer:", math.floor(num))

    # round up
    elif choice == "4":
        num = float(input("Enter number: "))
        print("Answer:", math.ceil(num))

    # circle area = pi * r * r
    elif choice == "5":
        r = int(input("Enter radius: "))
        area = math.pi * r * r
        print("Answer:", round(area, 2))

    elif choice == "6":
        print("Bye!")
        break

    else:
        print("Wrong choice")