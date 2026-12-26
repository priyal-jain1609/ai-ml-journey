# 1. *API call:* Used requests.get() to fetch 10 users from internet. Status 200 = success.
# 2. *JSON → Python:* response.json() converted JSON data into Python list of dictionaries.
# 3. *Clean fields:* Picked only id, name, email, city, company — including nested fields like user["address"]["city"].
# 4. *Save files:* Made pandas table, saved users.csv, and saved raw data as users.json using json.dump.
# 5. *Logging:* Wrote INFO/ERROR diary messages with date and time.
# 6. *Exception handling:* Called a wrong website inside try/except — error was caught, program did not crash.

# One line: *You built a small data pipeline: Internet API → JSON → clean table → CSV/JSON files, with logging and error handling.*


import requests
import pandas as pd

import json
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

url = "https://jsonplaceholder.typicode.com/users"

response= requests.get(url ,timeout=10)

print("Status code:", response.status_code)

data = response.json() #convert json into python

print("Total users:", len(data))
print(data[0])


rows = []

for user in data:
    rows.append({
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "city": user["address"]["city"],
        "company": user["company"]["name"],
    })

df = pd.DataFrame(rows)
print(df)

df.to_csv("users.csv", index=False)
print("Saved users.csv with", len(df), "rows")

#-------------------------------------------------------------------
with open("users.json", "w") as file:
    json.dump(data, file, indent=2)  #convert python into json

logging.info("Saved users.json and users.csv")

try:
    bad_response = requests.get("https://wrong-website-xyz123.com", timeout=5)
    print(bad_response.status_code)
except requests.exceptions.RequestException as error:
    logging.error(f"API call failed: {error}")
    print("Handled error safely, program did not crash")

