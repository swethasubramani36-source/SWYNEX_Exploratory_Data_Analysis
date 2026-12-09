
import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("cleaned_customer_sales_data.csv")

# Display basic information
print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

import matplotlib.pyplot as plt

# Age distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Age"], bins=20, edgecolor="black")

plt.title("Distribution of Customer Ages")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.savefig("age_distribution.png")

plt.show()
# Age distribution (excluding unusual values for visualization)
normal_ages = df[(df["Age"] >= 0) & (df["Age"] <= 100)]

plt.figure(figsize=(8, 5))
plt.hist(normal_ages["Age"], bins=20, edgecolor="black")

plt.title("Customer Age Distribution (0–100 Years)")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.savefig("age_distribution_filtered.png")

plt.show()
# Purchase Amount Distribution
plt.figure(figsize=(8, 5))

plt.hist(df["Purchase_Amount"], bins=30, edgecolor="black")

plt.title("Distribution of Purchase Amounts")
plt.xlabel("Purchase Amount")
plt.ylabel("Number of Customers")
plt.savefig("purchase_distribution.png")

plt.show()
# Purchase Amount Distribution (Focused View)
normal_purchases = df[
    (df["Purchase_Amount"] >= 0) &
    (df["Purchase_Amount"] <= 100000)
]

plt.figure(figsize=(8, 5))

plt.hist(normal_purchases["Purchase_Amount"], bins=30, edgecolor="black")

plt.title("Purchase Amount Distribution (₹0–₹1,00,000)")
plt.xlabel("Purchase Amount")
plt.ylabel("Number of Customers")
plt.savefig("purchase_distribution_filtered.png")

plt.show()
# Check how many records have the median purchase amount
print("Records with purchase amount ₹24,330:")
print((df["Purchase_Amount"] == 24330).sum())
# Feedback Score Distribution
plt.figure(figsize=(8, 5))

plt.hist(df["Feedback_Score"], bins=10, edgecolor="black")

plt.title("Distribution of Customer Feedback Scores")
plt.xlabel("Feedback Score")
plt.ylabel("Number of Customers")
plt.savefig("feedback_distribution.png")

plt.show()
# Group Feedback Scores
low_feedback = (df["Feedback_Score"] <= 3).sum()
medium_feedback = (
    (df["Feedback_Score"] >= 4) &
    (df["Feedback_Score"] <= 7)
).sum()
high_feedback = (df["Feedback_Score"] >= 8).sum()

print("\nFeedback Score Analysis:")
print("Low Feedback (1-3):", low_feedback)
print("Medium Feedback (4-7):", medium_feedback)
print("High Feedback (8-10):", high_feedback)
# Gender Distribution
gender_counts = df["Gender"].value_counts()

print("\nGender Distribution:")
print(gender_counts)

plt.figure(figsize=(7, 5))
gender_counts.plot(kind="bar", edgecolor="black")

plt.title("Customer Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")

plt.xticks(rotation=0)
plt.savefig("gender_distribution.png")
plt.show()
# Check Unknown Gender Records
unknown_gender = df[df["Gender"] == "Unknown"]

print("\nUnknown Gender Records:")
print("Total:", len(unknown_gender))
print(unknown_gender.head())
# City Distribution
city_counts = df["City"].value_counts()

print("\nTop 10 Cities:")
print(city_counts.head(10))

plt.figure(figsize=(10, 5))
city_counts.head(10).plot(kind="bar", edgecolor="black")

plt.title("Top 10 Cities by Customer Count")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("city_distribution.png")
plt.show()
# Signup Date Analysis
df["Signup_Date"] = pd.to_datetime(df["Signup_Date"], errors="coerce")

print("\nSignup Date Range:")
print("Earliest:", df["Signup_Date"].min())
print("Latest:", df["Signup_Date"].max())

print("\nCustomers signed up by year:")
print(df["Signup_Date"].dt.year.value_counts().sort_index())
# Final Numerical Analysis
print("\nFinal Numerical Analysis:")

print("\nAverage Age:", df["Age"].mean())
print("Average Purchase Amount:", df["Purchase_Amount"].mean())
print("Average Feedback Score:", df["Feedback_Score"].mean())

print("\nPurchase Amount Statistics:")
print(df["Purchase_Amount"].describe())
