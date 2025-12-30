import pandas as pd

transactions = pd.read_csv("data/transactions.csv")
users = pd.read_csv("data/users.csv")

# Merge user info with transactions
merged = transactions.merge(users, on="user_id")

# Failure rate by user type
failure_by_user_type = (
    merged.groupby("user_type")["payment_status"]
    .apply(lambda x: (x == "Failed").mean() * 100)
)

print("Payment Failure Rate by User Type:")
print(failure_by_user_type)
