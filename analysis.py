import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("/Users/tanushree/Desktop/Internship/inspire_Softech/Customer_Behaviour_Dataset.csv")

print("\n🔹 CUSTOMER PURCHASE BEHAVIOUR ANALYSIS 🔹\n")

total_revenue = df["Purchase Amount (USD)"].sum()
print(f"Total Revenue: ${total_revenue}")

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0,18,30,50,70,100],
    labels=["Teen","Young Adult","Adult","Senior Adult","Elder"]
)
gender_revenue = df.groupby("Gender")["Purchase Amount (USD)"].sum()
location_revenue = df.groupby("Location")["Purchase Amount (USD)"].sum()
item_count = df["Item Purchased"].value_counts()
category_revenue = df.groupby("Category")["Purchase Amount (USD)"].sum()
plt.figure(figsize=(7,5))
df["Age_Group"].value_counts().plot(kind="bar")
plt.title("Number of Customers by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Count")
plt.tight_layout()
plt.show()
plt.figure(figsize=(7,5))
gender_revenue.plot(kind="bar")
plt.title("Revenue by Gender")
plt.xlabel("Gender")
plt.ylabel("Revenue (USD)")
plt.tight_layout()
plt.show()
plt.figure(figsize=(10,5))
location_revenue.plot(kind="bar")
plt.title("Revenue by Location")
plt.xlabel("City")
plt.ylabel("Revenue (USD)")
plt.tight_layout()
plt.show()
plt.figure(figsize=(7,5))
category_revenue.plot(kind="pie", autopct="%0.1f%%")
plt.title("Category-wise Revenue Distribution")
plt.ylabel("") 
plt.tight_layout()
plt.show()
plt.figure(figsize=(8,5))
item_count.plot(kind="bar")
plt.title("Most Purchased Items")
plt.xlabel("Items")
plt.ylabel("Count")
plt.tight_layout()
plt.show()
high_value = df[df["Purchase Amount (USD)"] > 70]
labels = ["High Value (> $70)", "Other Purchases"]
sizes = [len(high_value), len(df)-len(high_value)]
plt.figure(figsize=(6,6))
plt.pie(sizes, labels=labels, autopct="%0.1f%%")
plt.title("High Value Purchase Percentage")
plt.tight_layout()
plt.show()

print("\n🔹 ALL GRAPHS GENERATED SUCCESSFULLY 🔹")
