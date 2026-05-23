import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("tips.csv")

print("FIRST 5 ROWS")
print(df.head())


print("\nDATASET INFO")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nSTATISTICAL SUMMARY")
print(df.describe())


plt.figure(figsize=(8,5))
sns.barplot(x='day', y='total_bill', data=df)

plt.title("Total Bill by Day")
plt.show()


plt.figure(figsize=(6,4))
sns.barplot(x='sex', y='tip', data=df)

plt.title("Tips by Gender")
plt.show()
plt.figure(figsize=(8,5))
sns.histplot(df['total_bill'], bins=20)

plt.title("Bill Distribution")
plt.show()


plt.figure(figsize=(8,6))

numeric_df = df.select_dtypes(include=['number'])

sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')

plt.title("Correlation Heatmap")
plt.show()

print("\nRESTAURANT SALES ANALYSIS COMPLETED SUCCESSFULLY")