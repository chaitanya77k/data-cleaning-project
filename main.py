import pandas as pd
import matplotlib.pyplot as plt

# Read Excel file
df = pd.read_excel("sales_data.xlsx")

print("Original Data")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["age"] = df["age"].fillna(df["age"].mean())
df["salary"] = df["salary"].fillna(df["salary"].mean())

print("\nCleaned Data")
print(df)

# Save cleaned data
df.to_excel("cleaned_data.xlsx", index=False)

# Create graph
df["salary"].plot(kind='bar')

plt.title("Salary Report")
plt.xlabel("Employees")
plt.ylabel("Salary")

plt.show()

print("\nProject Completed Successfully")