import pandas as pd

df = pd.read_csv("data/user_behavior.csv")

# Users who reached checkout
checkout_users = set(df[df["event"] == "checkout"]["user_id"])

# Users who purchased
purchased_users = set(df[df["event"] == "purchase"]["user_id"])

# Users who abandoned checkout
abandoned_users = checkout_users - purchased_users

if len(checkout_users) > 0:
    abandonment_rate = (len(abandoned_users) / len(checkout_users)) * 100
else:
    abandonment_rate = 0

print("Users who reached checkout:", len(checkout_users))
print("Users who abandoned checkout:", len(abandoned_users))
print("Cart Abandonment Rate:", round(abandonment_rate, 2), "%")
