import pandas as pd
import random
from datetime import datetime

USERS = range(1, 101)
events = []

for user in USERS:
    # Every user visits
    events.append({"user_id": user, "event": "visit"})

    added_to_cart = random.choice([True, True, False])
    checkout = added_to_cart and random.choice([True, False])
    purchased = checkout and random.choice([True, False])

    if added_to_cart:
        events.append({"user_id": user, "event": "add_to_cart"})

    if checkout:
        events.append({"user_id": user, "event": "checkout"})

    if purchased:
        events.append({"user_id": user, "event": "purchase"})
    else:
        if checkout:
            events.append({"user_id": user, "event": "drop"})

df = pd.DataFrame(events)
df.to_csv("data/user_behavior.csv", index=False)

print("user_behavior.csv created successfully")
