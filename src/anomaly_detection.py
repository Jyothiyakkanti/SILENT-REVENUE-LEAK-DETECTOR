import pandas as pd

# Load transaction data
df = pd.read_csv("data/transactions.csv")

# Convert date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# Group by date and count failed payments
daily_failures = (
    df[df["payment_status"] == "Failed"]
    .groupby(df["order_date"].dt.date)
    .size()
)

# Calculate mean and standard deviation
mean_failures = daily_failures.mean()
std_failures = daily_failures.std()

# Z-score calculation
z_scores = (daily_failures - mean_failures) / std_failures

# Detect anomalies
anomalies = z_scores[abs(z_scores) > 2]

print("Average daily failures:", round(mean_failures, 2))
print("Detected anomaly days:")

if anomalies.empty:
    print("No major anomalies detected")
else:
    for date, score in anomalies.items():
        print(f"Date: {date}, Z-score: {round(score, 2)}")
