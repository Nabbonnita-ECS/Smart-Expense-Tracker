 
import csv
import os 
from datetime import datetime
import matplotlib.pyplot as plt
print("Saving file in:", os.getcwd())
import matplotlib.pyplot as plt
import csv
print("===== SMART EXPENSE TRACKER =====")

name = input("Enter your name: ")

salary = float(input("Enter your monthly income: ₹"))

food = float(input("Food Expense: ₹"))
travel = float(input("Travel Expense: ₹"))
shopping = float(input("Shopping Expense: ₹"))
bills = float(input("Bills Expense: ₹"))
other = float(input("Other Expense: ₹"))

expense = food + travel + shopping + bills + other

balance = salary - expense
savings_percentage = (balance / salary) * 100

current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print("\n===== RESULT =====")
print("Name:", name)
print("Income: ₹", salary)
print("Food Expense: ₹", food)
print("Travel Expense: ₹", travel)
print("Shopping Expense: ₹", shopping)
print("Bills Expense: ₹", bills)
print("Other Expense: ₹", other)
print("Expenses: ₹", expense)
print("Remaining Balance: ₹", balance)
print(f"Savings Percentage: {savings_percentage:.2f}%")
if balance > 0:
    print("Great! You are saving money.")
elif balance == 0:
    print("Your income and expenses are equal.")
else:
    print("Warning! You are spending more than your income.")

labels = ["Food", "Travel", "Shopping", "Bills", "Other"]
expenses = [food, travel, shopping, bills, other]

plt.pie(expenses, labels=labels, autopct="%1.1f%%")
plt.title("Monthly Expense Distribution")
plt.show()
import os

file_path = os.path.join(os.path.expanduser("~"), "Desktop", "expenses.csv")
with open(file_path, "a", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        current_time,
        name,
        salary,
        food,
        travel,
        shopping,
        bills,
        other,
        expense,
        balance,
        savings_percentage
    ])

print("Data saved successfully in expenses.csv")
print("FILE SAVED AT:", file_path)