
import pandas as pd
from pathlib import Path

# 1. Set up project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "01_Data" / "Raw"
CLEAN_DIR = PROJECT_DIR / "01_Data" / "Cleaned"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)

# 2. Load original datasets
claims = pd.read_csv(RAW_DIR / "claims.csv")
providers = pd.read_csv(RAW_DIR / "providers.csv")
denial_reasons = pd.read_csv(RAW_DIR / "denial_reasons.csv")

# 3. Convert date columns into proper dates
date_columns = [
    "service_date",
    "submission_date",
    "payment_date"
]

for column in date_columns:
    claims[column] = pd.to_datetime(
        claims[column],
        errors="raise"
    )

# 4. Treat CPT codes as identifiers, not measurements
claims["cpt_code"] = claims["cpt_code"].astype("string")

# 5. Standardise text fields
text_columns = [
    "claim_id", "patient_id", "payer_type", "payer_name",
    "provider_id", "icd10_code", "cpt_code", "status",
    "carc_code", "denial_reason", "auth_required"
]

for column in text_columns:
    claims[column] = claims[column].str.strip()

for column in providers.select_dtypes(include=["object", "string"]):
    providers[column] = providers[column].str.strip()

for column in denial_reasons.select_dtypes(include=["object", "string"]):
    denial_reasons[column] = denial_reasons[column].str.strip()

# 6. Create days-to-payment measure
# Missing payment dates remain missing
claims["days_to_payment"] = (
    claims["payment_date"] - claims["submission_date"]
).dt.days

# 7. Save cleaned datasets
claims.to_csv(CLEAN_DIR / "claims_cleaned.csv", index=False)
providers.to_csv(CLEAN_DIR / "providers_cleaned.csv", index=False)
denial_reasons.to_csv(CLEAN_DIR / "denial_reasons_cleaned.csv", index=False)

# 8. Print cleaning summary
print("CLEANING COMPLETED SUCCESSFULLY")

print("\nClaims shape:", claims.shape)
print("Providers shape:", providers.shape)
print("Denial reasons shape:", denial_reasons.shape)

print("\nMissing payment dates:", claims["payment_date"].isna().sum())
print("Missing authorisation times:", claims["auth_turnaround_hrs"].isna().sum())

print("\nDays-to-payment summary:")
print(claims["days_to_payment"].describe())

print("\nCleaned files saved in:", CLEAN_DIR)
