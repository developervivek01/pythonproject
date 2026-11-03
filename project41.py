"""DAY 41 - Employee Data Manager (pandas)"""

import pandas as pd

# step 1: make the data
name = ["Amit", "Priya", "Rahul", "Sneha"]
age = [25, 30, 22, 28]
city = ["Indore", "Delhi", "Mumbai", "Indore"]
salary = [50000, 65000, 40000, 58000]

data = {
    "Name": name,
    "Age": age,
    "City": city,
    "Salary": salary
}

# step 2: make the table (DataFrame)
df = pd.DataFrame(data)

while True:
    print("\n--- EMPLOYEE MANAGER ---")
    print("1.Show all")
    print("2.Search by city")
    print("3.Sort by salary")
    print("4.Add employee")
    print("5.Exit")
    choice = input("Choose: ")

    # show the whole table
    if choice == "1":
        print(df)

    # keep only rows of one city
    elif choice == "2":
        place = input("Enter city: ")
        result = df[df["City"] == place]
        if result.empty:
            print("No one found")
        else:
            print(result)

    # high to low
    elif choice == "3":
        new = df.sort_values("Salary")
        print(new[::-1])

    # add a new row at the end
    elif choice == "4":
        n = input("Name: ")
        a = int(input("Age: "))
        c = input("City: ")
        s = int(input("Salary: "))
        df.loc[len(df)] = [n, a, c, s]
        print("Employee added!")

    elif choice == "5":
        print("Bye!")
        break

    else:
        print("Wrong choice")