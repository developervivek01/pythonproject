"""DAY 47 - Expense Tracker"""

import pandas as pd
import os

file = "expenses.csv"
cols = ["Item", "Category", "Amount"]

# load old data, or start a new table
if os.path.exists(file):
    df = pd.read_csv(file)
else:
    df = pd.DataFrame(columns=cols)

while True:
    print("\n--- EXPENSE TRACKER ---")
    print("1.Add expense")
    print("2.Show all")
    print("3.Total spent")
    print("4.By category")
    print("5.Delete last")
    print("6.Exit")
    choice = input("Choose: ")

    if choice == "1":
        item = input("Item: ")
        cat = input("Category: ")
        amount = int(input("Amount: "))
        df.loc[len(df)] = [item, cat, amount]
        df.to_csv(file, index=False)
        print("Added!")

    elif choice == "2":
        if df.empty:
            print("No expenses yet")
        else:
            print(df)

    elif choice == "3":
        total = df["Amount"].sum()
        print("Total spent: Rs", total)

    elif choice == "4":
        by = df.groupby("Category")["Amount"]
        print(by.sum().to_frame())

    elif choice == "5":
        if df.empty:
            print("Nothing to delete")
        else:
            df = df.drop(len(df) - 1)
            df.to_csv(file, index=False)
            print("Deleted last one!")

    elif choice == "6":
        print("Bye!")
        break

    else:
        print("Wrong choice")