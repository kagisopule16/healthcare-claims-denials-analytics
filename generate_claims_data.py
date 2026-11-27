"""
Synthetic US claims & denials dataset generator.
All data is fake. No real patient, payer or client data is used (HIPAA/POPIA safe).
Outputs: claims.csv, providers.csv, denial_reasons.csv
Requires: pandas, numpy  (pip install pandas numpy)
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 5000

# ---------- Lookups ----------
providers = pd.DataFrame({
    "provider_id": [f"PRV{i:03d}" for i in range(1, 41)],
    "provider_type": rng.choice(
        ["Hospital", "Clinic", "Skilled Nursing", "Pharmacy", "Imaging Centre"],
        40, p=[0.25, 0.30, 0.20, 0.10, 0.15]),
    "state": rng.choice(["TX", "FL", "CA", "NY", "OH", "GA", "IL"], 40),
})

denial_reasons = pd.DataFrame([
    # carc, reason, category, fixable_at_intake, weight
    ("CO-197", "Prior auth / precertification absent", "Authorization", "Y", 0.30),
    ("CO-16",  "Claim lacks required information",     "Front-end data", "Y", 0.18),
    ("CO-27",  "Coverage terminated at date of service", "Eligibility", "Y", 0.12),
    ("CO-18",  "Duplicate claim",                        "Billing",       "Y", 0.10),
    ("CO-29",  "Timely filing limit exceeded",           "Billing",       "N", 0.08),
    ("CO-11",  "Diagnosis inconsistent with procedure",  "Coding",        "Y", 0.12),
    ("CO-50",  "Not medically necessary",                "Clinical",      "N", 0.10),
], columns=["carc_code", "denial_reason", "category", "fixable_at_intake", "weight"])

icd10 = ["E11.9", "I10", "J45.909", "M54.5", "N39.0", "K21.9", "F32.9", "S72.001A", "I50.9", "J18.9"]
cpt = ["99213", "99214", "99223", "70553", "72148", "27447", "43239", "93000", "97110", "80053"]
cpt_price = dict(zip(cpt, [150, 220, 380, 1400, 900, 18000, 2400, 90, 120, 60]))
auth_cpts = {"70553", "72148", "27447", "43239", "99223"}  # codes that need prior auth

# ---------- Payer profiles ----------
payers = {
    "Commercial": dict(names=["Plan A", "Plan B", "Plan C"], p=0.55, pay_mean=32, deny=0.14),
    "Medicare":   dict(names=["Medicare FFS", "Medicare Adv X"], p=0.30, pay_mean=24, deny=0.10),
    "Medicaid":   dict(names=["State Medicaid TX", "State Medicaid FL"], p=0.15, pay_mean=48, deny=0.22),
}

# ---------- Build claims ----------
rows = []
payer_types = rng.choice(list(payers), N, p=[v["p"] for v in payers.values()])
start = pd.Timestamp("2025-01-01")

for i, pt in enumerate(payer_types):
    prof = payers[pt]
    code = rng.choice(cpt)
    billed = round(cpt_price[code] * rng.uniform(0.9, 1.25), 2)
    service = start + pd.Timedelta(days=int(rng.integers(0, 365)))
    submit = service + pd.Timedelta(days=int(rng.integers(1, 15)))
    auth_req = code in auth_cpts
    auth_hrs = round(float(rng.gamma(3, 14)), 1) if auth_req else np.nan  # mean ~42h
    # Denial probability: payer base rate, higher if auth required but slow/missing
    p_deny = prof["deny"] + (0.12 if auth_req and auth_hrs > 72 else 0)
    denied = rng.random() < p_deny

    status, carc, reason, paid, pay_date = "Paid", None, None, 0.0, pd.NaT
    if denied:
        d = denial_reasons.sample(1, weights="weight", random_state=int(rng.integers(1e9))).iloc[0]
        carc, reason = d.carc_code, d.denial_reason
        status = str(rng.choice(["Denied", "Resubmitted", "Written Off"], p=[0.55, 0.35, 0.10]))
        if status == "Resubmitted":
            paid = round(billed * rng.uniform(0.5, 0.8), 2)
            pay_date = submit + pd.Timedelta(days=int(rng.normal(prof["pay_mean"] + 30, 10)))
    else:
        if rng.random() < 0.06:
            status = "Pending"
        else:
            paid = round(billed * rng.uniform(0.55, 0.85), 2)
            pay_date = submit + pd.Timedelta(days=max(5, int(rng.normal(prof["pay_mean"], 9))))

    rows.append([
        f"CLM{i+1:05d}", f"PAT{rng.integers(1, 2500):05d}", pt, rng.choice(prof["names"]),
        rng.choice(providers.provider_id), service.date(), submit.date(),
        pay_date.date() if pd.notna(pay_date) else None,
        rng.choice(icd10), code, billed, paid, status, carc, reason,
        "Y" if auth_req else "N", auth_hrs,
    ])

claims = pd.DataFrame(rows, columns=[
    "claim_id", "patient_id", "payer_type", "payer_name", "provider_id",
    "service_date", "submission_date", "payment_date", "icd10_code", "cpt_code",
    "billed_amount", "paid_amount", "status", "carc_code", "denial_reason",
    "auth_required", "auth_turnaround_hrs",
])

claims.to_csv("claims.csv", index=False)
providers.to_csv("providers.csv", index=False)
denial_reasons.drop(columns="weight").to_csv("denial_reasons.csv", index=False)

denied_share = claims.status.isin(["Denied", "Resubmitted", "Written Off"]).mean()
print(f"Rows: {len(claims)} | Denial rate: {denied_share:.1%}")
print(claims.denial_reason.value_counts().head(3))
