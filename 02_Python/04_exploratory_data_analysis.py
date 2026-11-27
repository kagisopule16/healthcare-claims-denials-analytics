
import pandas as pd
from pathlib import Path

# Locate project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = PROJECT_DIR / "01_Data" / "Cleaned"

# Load cleaned claims
claims = pd.read_csv(CLEAN_DIR / "claims_cleaned.csv")

# 1. Claim status breakdown
print("\nCLAIM STATUS BREAKDOWN")
print(claims["status"].value_counts())

# 2. Strict denial count and rate
denied_claims = claims[claims["status"] == "Denied"]

denial_rate = len(denied_claims) / len(claims) * 100

print("\nSTRICT DENIAL ANALYSIS")
print("Denied claims:", len(denied_claims))
print(f"Denial rate: {denial_rate:.2f}%")

# 3. Broader denial-related group
denial_related = claims[
    claims["status"].isin(["Denied", "Resubmitted", "Written Off"])
]

print("\nBROADER DENIAL-RELATED ANALYSIS")
print("Claims:", len(denial_related))
print(f"Percentage: {len(denial_related) / len(claims) * 100:.2f}%")

print("\nEDA STARTER ANALYSIS COMPLETED!")


# 4. Payer performance analysis

print("\n" + "=" * 50)
print("PAYER PERFORMANCE ANALYSIS")
print("=" * 50)

# Total claims per payer
payer_claims = claims.groupby("payer_name").size()

# Strictly denied claims per payer
payer_denied = (
    claims[claims["status"] == "Denied"]
    .groupby("payer_name")
    .size()
)

# Combine into one summary
payer_summary = pd.DataFrame({
    "total_claims": payer_claims,
    "denied_claims": payer_denied
}).fillna(0)

payer_summary["denied_claims"] = (
    payer_summary["denied_claims"].astype(int)
)

# Calculate strict denial rate
payer_summary["denial_rate_pct"] = (
    payer_summary["denied_claims"]
    / payer_summary["total_claims"] * 100
)

# Average days to payment
average_payment_days = (
    claims.groupby("payer_name")["days_to_payment"]
    .mean()
)

payer_summary["avg_days_to_payment"] = average_payment_days

# Sort by denial rate
payer_summary = payer_summary.sort_values(
    "denial_rate_pct", ascending=False
)

print("\nPAYER PERFORMANCE SUMMARY")
print(payer_summary.round(2))

# Save results
OUTPUT_DIR = PROJECT_DIR / "01_Data" / "Cleaned"

payer_summary.to_csv(
    OUTPUT_DIR / "payer_performance.csv"
)

print("\nPayer performance analysis saved!")

print(payer_summary.round(2))
print("\nPAYER PERFORMANCE TABLE")
print(payer_summary.round(2).to_string())


# 5. Denial reason analysis

print("\n" + "=" * 50)
print("DENIAL REASON ANALYSIS")
print("=" * 50)

denied_claims = claims[claims["status"] == "Denied"].copy()

reason_summary = (
    denied_claims.groupby(["carc_code", "denial_reason"])
    .agg(
        denied_claims=("claim_id", "count"),
        total_billed=("billed_amount", "sum")
    )
    .reset_index()
)

reason_summary["percentage"] = (
    reason_summary["denied_claims"]
    / len(denied_claims) * 100
)

reason_summary = reason_summary.sort_values(
    "denied_claims", ascending=False
)

print("\nDENIAL REASONS SUMMARY")
print(reason_summary.round(2).to_string(index=False))

reason_summary.to_csv(
    OUTPUT_DIR / "denial_reason_analysis.csv",
    index=False
)

print("\nDenial reason analysis saved!")


# 6. Financial impact of denied claims

print("\n" + "=" * 50)
print("FINANCIAL IMPACT ANALYSIS")
print("=" * 50)

total_billed = claims["billed_amount"].sum()

denied_billed = denied_claims["billed_amount"].sum()

denied_percentage = (
    denied_billed / total_billed * 100
)

print(f"\nTotal billed amount: ${total_billed:,.2f}")
print(f"Denied billed amount: ${denied_billed:,.2f}")
print(f"Percentage of billed value denied: {denied_percentage:.2f}%")

# Top two denial reasons
top_two_billed = reason_summary.head(2)["total_billed"].sum()

print(
    f"\nBilled amount linked to top two denial reasons: "
    f"${top_two_billed:,.2f}"
)

print("\nFinancial impact analysis completed!")
