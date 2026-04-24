import csv
import os
from datetime import datetime

FILE_NAME="expenses.csv"

def intialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME,"w",newline="") as file:
            writer=csv.writer(file)
            writer.writerow(["Date","Category","Amount","Description"])


def add_expense():
    # ---- Date Input ----
    user_input = input("Enter date (DD-MM-YYYY or YYYY-MM-DD) or press Enter for today: ").strip()
    if user_input == "":
        date = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            # Try DD-MM-YYYY
            date_obj = datetime.strptime(user_input, "%d-%m-%Y")
            date = date_obj.strftime("%Y-%m-%d")
        except:
            try:
                # Try YYYY-MM-DD
                date_obj = datetime.strptime(user_input, "%Y-%m-%d")
                date = date_obj.strftime("%Y-%m-%d")
            except:
                print("Invalid date format! Please try again.\n")
                return
    category = input("Enter category (Food, Travel, etc.): ").strip()
    try:
        amount = float(input("Enter amount: "))
    except:
        print("Invalid amount! Must be a number.\n")
        return
    description = input("Enter description: ").strip()

    # ---- Save to CSV ----
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("✅ Expense added successfully!\n")

def view_expenses():
    with open(FILE_NAME,"r") as file:
        reader=csv.DictReader(file)
        print("\n---All Expenses---")
        for row in reader:
            print(row)
    print()


def filter_by_date():
    search_date = input("Enter date (YYYY-MM-DD): ")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        print(f"\n--- Expenses on {search_date} ---")
        found = False
        for row in reader:
            if row[0] == search_date:   # index 0 = date
                print(row)
                found = True
        if not found:
            print("No records found")

def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                total += float(row["Amount"])
            except:
                print("⚠️ Skipping invalid row:", row)

    print(f"\n💰 Total Expense: {total}\n")

def category_report():
    categories = {}
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

    print("\n--- Category-wise Report ---")
    for cat, amt in categories.items():
        print(f"{cat}: {amt}")
    print()


def menu():
    intialize_file()

    while True:
        print("=====Expense Tracker=====")
        print("1.Add Expense")
        print("2.View All Expenses")
        print("3.Filter by Date")
        print("4.Total Expense")
        print("5.Category Report")
        print("6.Exit")

        choice=int(input("Enter your choice:"))
        if choice==1:
            add_expense()
        elif choice==2:
            view_expenses()
        elif choice==3:
            filter_by_date()
        elif choice==4:
            total_expense()
        elif choice==5:
            category_report()
        elif choice==6:
            print("Exiting...!")
            break
        else:
            print("Invalid Input..Try Again!!")

menu()
