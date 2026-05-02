
import pandas as pd

df = pd.read_csv('sales_data.csv')

print("\n--- Dataset Overview ---")
print("Shape of dataset:", df.shape)
print("\nColumns:", df.columns)
print("\nData Types:\n", df.dtypes)

df.fillna(0, inplace=True)
df.drop_duplicates(inplace=True)

total_revenue = df['Total_Sales'].sum()

best_product = df.groupby('Product')['Quantity'].sum().idxmax()

top_revenue_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

average_order_value = df['Total_Sales'].mean()

print("\n--- Sales Report ---")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Best-Selling Product (by quantity): {best_product}")
print(f"Top Revenue Generating Product: {top_revenue_product}")
print(f"Average Order Value: ₹{average_order_value:,.2f}")

with open("analysis_summary.txt", "w") as file:
    file.write("Sales Analysis Report\n")
    file.write("----------------------\n")
    file.write(f"Total Revenue: ₹{total_revenue:,.2f}\n")
    file.write(f"Best-Selling Product: {best_product}\n")
    file.write(f"Top Revenue Product: {top_revenue_product}\n")
    file.write(f"Average Order Value: ₹{average_order_value:,.2f}\n")

print("\nReport saved as analysis_summary.txt")