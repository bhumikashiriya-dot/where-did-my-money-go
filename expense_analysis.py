import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/expenses.csv")
total = df["Amount"].sum()

print("Total Money Spent: ₹", total)
average = df["Amount"].mean()

print("Average Expense: ₹", average)
maximum = df["Amount"].max()

print("Highest Expense: ₹", maximum)
minimum = df["Amount"].min()

print("Lowest Expense: ₹", minimum)
category = df.groupby("Category")["Amount"].sum()

print(category)
highest = category.idxmax()

print("Highest Spending Category:", highest)
saving = total * 0.20

print("Possible Savings: ₹", saving)
category.plot(kind="bar")

plt.title("Expenses by Category")

plt.xlabel("Category")

plt.ylabel("Amount")

plt.savefig("images/category_expense.png")

plt.show()

category.plot(kind="pie", autopct="%1.1f%%")

plt.ylabel("")

plt.title("Expense Distribution")

plt.savefig("images/pie_chart.png")

plt.show()

df["Date"] = pd.to_datetime(df["Date"])
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()
monthly = df.groupby("Month")["Amount"].sum()

print(monthly)
monthly.plot(kind="line", marker="o")

plt.title("Monthly Expenses")

plt.savefig("images/monthly_expense.png")

plt.show()

