import pandas as pd
import random

users = []

for user_id in range(1, 101):
    users.append({
        "user_id": user_id,
        "user_type": random.choice(["New", "Returning"]),
        "device": random.choice(["Android", "iOS", "Web"]),
        "city": random.choice(["Bangalore", "Hyderabad", "Chennai", "Delhi"])
    })

df = pd.DataFrame(users)
df.to_csv("data/users.csv", index=False)

print("users.csv created successfully")
