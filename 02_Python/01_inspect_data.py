
import pandas as pd
from pathlib import Path

# Locate the project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "01_Data" / "Raw"

# Load the three datasets
claims = pd.read_csv(RAW_DIR / "claims.csv")
providers = pd.read_csv(RAW_DIR / "providers.csv")
denial_reasons = pd.read_csv(RAW_DIR / "denial_reasons.csv")

# Function to inspect each dataset
def inspect_dataset(name, dataframe):
    print("\n" + "=" * 60)
    print(f"DATASET: {name}")
    print("=" * 60)

    print("\nShape (rows, columns):")
    print(dataframe.shape)

    print("\nColumn names:")
    print(dataframe.columns.tolist())

    print("\nData types:")
    print(dataframe.dtypes)

    print("\nMissing values:")
    print(dataframe.isnull().sum())

    print("\nDuplicate rows:")
    print(dataframe.duplicated().sum())

    print("\nFirst 5 records:")
    print(dataframe.head())

# Inspect all three datasets
inspect_dataset("Claims", claims)
inspect_dataset("Providers", providers)
inspect_dataset("Denial Reasons", denial_reasons)

print("\nData inspection completed successfully!")
