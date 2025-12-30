import pandas as pd

# Load transaction data
df = pd.read_csv("data/transactions.csv")

# Basic counts
total_orders = len(df)
failed_orders = len(df[df["payment_status"] == "Failed"])

# Rates
failure_rate = (failed_orders / total_orders) * 100

# Revenue calculations
successful_revenue = df[df["payment_status"] == "Success"]["order_value"].sum()
lost_revenue = df[df["payment_status"] == "Failed"]["order_value"].sum()

print("Total Orders:", total_orders)
print("Failed Orders:", failed_orders)
print("Payment Failure Rate:", round(failure_rate, 2), "%")
print("Total Successful Revenue: ₹", successful_revenue)
print("Estimated Revenue Lost: ₹", lost_revenue)
