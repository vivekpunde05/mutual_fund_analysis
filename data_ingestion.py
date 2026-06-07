import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")

for file in RAW_DIR.glob("*.csv"):
    print("=" * 80)
    
    print(f"Dataset: {file.name}")

    df = pd.read_csv(file)

    print("\nShape:")
    print(df.shape)

    print("\nDtypes:")
    print(df.dtypes)

    print("\nHead:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())