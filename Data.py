import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("Sample - Superstore.csv", encoding ="latin1")

sales = df.groupby("Category")["Sales"].sum()
plt.figure(figsize=(8,6))
plt.bar(sales.index, sales.values)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel(" Total Sales")
plt.show()

profit = df.groupby("Region")["Profit"].sum()
plt.figure(figsize=(8,5))
plt.bar(profit.index, profit.values)
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df["Sales"],bins=20)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

plt.figure(figsize=(8,5))
plt.boxplot(df["Sales"])
plt.title("Sales Outliers")
plt.xlabel("Sales Outliers")
plt.ylabel("Sales")
plt.show()

segment= df.groupby ("Segment")["Sales"].sum()
plt.figure(figsize=(7,7))
plt.pie(segment.values, labels=segment.index, autopct='%1.1f%%', startangle=90)
plt.title("Sales by Segment")
plt.show()

numeric = df[["Sales","Profit","Quantity","Discount"]]
plt.figure(figsize=(6,5))
sns.heatmap(numeric.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.show()