import requests
import pandas as pd
from pathlib import Path

scheme_code = 125497
url = f"https://api.mfapi.in/mf/{scheme_code}"

response = requests.get(url)
response.raise_for_status()

data = response.json()

nav_df = pd.DataFrame(data["data"])

Path("data/raw").mkdir(parents=True, exist_ok=True)

nav_df.to_csv(
    f"data/raw/nav_{scheme_code}.csv",
    index=False
)

print("NAV data saved successfully.")