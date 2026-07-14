import matplotlib
matplotlib.use("TkAgg")

import pandas as pd

df = pd.read_csv("Sample - Superstore.csv", encoding ="latin1")

print(df.head())
print("shape of dataset : ")
print(df.shape)
print("\n column names: ")
print(df.columns)
print("\nDataset Information : ")
print(df.info())
print("\nMissing values: ")
print(df.isnull().sum())
print("\nsummary statistics: ")
print(df.describe())

import matplotlib.pyplot as plt
sales = df.groupby("Category")["Sales"].sum()

plt.bar(sales.index, sales.values)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

profit = df.groupby("Region")["Profit"].sum()

import matplotlib.pyplot as plt

plt.bar(profit.index, profit.values)
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.show

plt.hist(df["Sales"],bins=20)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

plt.scatter(df["Sales"], df["Profit"])
plt.title("sales vs profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

plt.boxplot(df["Sales"])
plt.title("Sales Outliers")
plt.show()