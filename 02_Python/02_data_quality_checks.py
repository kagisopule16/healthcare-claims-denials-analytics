
import pandas as pd
from pathlib import Path

# Locate project and load data
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "01_Data" / "Raw"

claims = pd.read_csv(RAW_DIR / "claims.csv")
providers = pd.read_csv(RAW_DIR / "providers.csv")
denial_reasons = pd.read_csv(RAW_DIR / "denial_reasons.csv")

print("\n1. CLAIM STATUS COUNTS")
print(claims["status"].value_counts(dropna=False))

print("\n2. MISSING PAYMENT DATES BY STATUS")
print(
    claims.groupby("status")["payment_date"]
    .apply(lambda x: x.isna().sum())
)

print("\n3. MISSING DENIAL CODES BY STATUS")
print(
    claims.groupby("status")["carc_code"]
    .apply(lambda x: x.isna().sum())
)

print("\n4. AUTHORISATION REQUIREMENTS")
print(claims["auth_required"].value_counts(dropna=False))

print("\n5. MISSING AUTHORISATION TIMES BY REQUIREMENT")
print(
    claims.groupby("auth_required")["auth_turnaround_hrs"]
    .apply(lambda x: x.isna().sum())
)

print("\n6. CLAIM ID DUPLICATES")
print("Duplicate claim IDs:", claims["claim_id"].duplicated().sum())

print("\n7. PROVIDER ID VALIDATION")
unknown_providers = set(claims["provider_id"]) - set(providers["provider_id"])
print("Unknown provider IDs:", len(unknown_providers))
print(unknown_providers)

print("\n8. DENIAL CODE VALIDATION")
claim_codes = set(claims["carc_code"].dropna())
lookup_codes = set(denial_reasons["carc_code"])
unknown_codes = claim_codes - lookup_codes

print("Unknown denial codes:", len(unknown_codes))
print(unknown_codes)

print("\n9. DATE CONVERSION CHECK")
for column in ["service_date", "submission_date", "payment_date"]:
    converted = pd.to_datetime(claims[column], errors="coerce")
    invalid = claims[column].notna() & converted.isna()
    print(f"{column}: {invalid.sum()} invalid dates")

print("\nAll data quality checks completed!")
