
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = PROJECT_DIR / "01_Data" / "Cleaned"
OUTPUT_DIR = PROJECT_DIR / "07_Screenshots"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned data
claims = pd.read_csv(CLEAN_DIR / "claims_cleaned.csv")
payer_summary = pd.read_csv(CLEAN_DIR / "payer_performance.csv")
reason_summary = pd.read_csv(CLEAN_DIR / "denial_reason_analysis.csv")

# Chart 1: Denial reasons
plt.figure(figsize=(11, 6))

plt.barh(
    reason_summary["denial_reason"],
    reason_summary["denied_claims"]
)

plt.title("Healthcare Claims by Denial Reason")
plt.xlabel("Number of Denied Claims")
plt.ylabel("Denial Reason")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "01_denial_reasons.png", dpi=300)
plt.close()

# Chart 2: Denial rate by payer
payer_summary = payer_summary.sort_values("denial_rate_pct")

plt.figure(figsize=(10, 6))

plt.barh(
    payer_summary["payer_name"],
    payer_summary["denial_rate_pct"]
)

plt.title("Claim Denial Rate by Payer")
plt.xlabel("Denial Rate (%)")
plt.ylabel("Payer")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "02_payer_denial_rates.png", dpi=300)
plt.close()

# Chart 3: Financial impact
total_billed = claims["billed_amount"].sum()

denied_billed = claims.loc[
    claims["status"] == "Denied",
    "billed_amount"
].sum()

plt.figure(figsize=(8, 6))

plt.bar(
    ["Total Billed", "Denied Billed"],
    [total_billed, denied_billed]
)

plt.title("Financial Impact of Denied Claims")
plt.ylabel("Billed Amount ($)")
plt.ticklabel_format(axis="y", style="plain")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "03_financial_impact.png", dpi=300)
plt.close()

print("All three charts created successfully!")
print(f"Charts saved in: {OUTPUT_DIR}")
