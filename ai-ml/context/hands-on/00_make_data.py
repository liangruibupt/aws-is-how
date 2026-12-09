"""00_make_data.py - deterministic loan-portfolio dataset (seed 42) + pandas ground truth.

Writes parquet files to ./data/ (git-ignored size is tiny) and results/ground_truth.json.
Business rules (hidden from raw data):
 R1 average default risk = exposure-weighted (by amount) default rate, not plain mean of default_flag
 R2 exposure = amount of loans with written_off_flag = 0
 R3 active customer = >=1 loan with status 'OPEN' opened within 12 months before REF_DATE (2026-12-01)
"""
import os, json
import numpy as np, pandas as pd
from common import HERE, REF_DATE, save_result

rng = np.random.default_rng(42)
N_CUST, N_LOAN = 120, 500
regions = ["NA", "EMEA", "APAC", "LATAM"]
segments = ["RETAIL", "SME", "CORPORATE"]
tiers = ["GOLD", "SILVER", "BRONZE"]

cust = pd.DataFrame({
    "customer_id": [f"C{i:04d}" for i in range(1, N_CUST + 1)],
    "name": [f"Customer {i:04d}" for i in range(1, N_CUST + 1)],
    "tier": rng.choice(tiers, N_CUST, p=[.2, .3, .5]),
    "region": rng.choice(regions, N_CUST, p=[.35, .3, .2, .15]),
})
cid = rng.choice(cust.customer_id, N_LOAN)
reg = cust.set_index("customer_id").loc[cid, "region"].values
seg = rng.choice(segments, N_LOAN, p=[.5, .3, .2])
base = {"RETAIL": 20_000, "SME": 120_000, "CORPORATE": 900_000}
amount = np.round(np.array([rng.lognormal(np.log(base[s]), .5) for s in seg]), 2)
# bigger loans default more often -> weighted != plain average
p_def = np.where(amount > 400_000, .22, np.where(amount > 80_000, .10, .06))
default = (rng.random(N_LOAN) < p_def).astype(int)
written_off = ((default == 1) & (rng.random(N_LOAN) < .4)).astype(int)
opened = pd.Timestamp("2022-01-01") + pd.to_timedelta(rng.integers(0, 1795, N_LOAN), unit="D")  # up to ~2026-11-30
status = np.where(written_off == 1, "WRITTEN_OFF",
         np.where(default == 1, "DEFAULTED", rng.choice(["OPEN", "CLOSED"], N_LOAN, p=[.6, .4])))
loans = pd.DataFrame({
    "loan_id": [f"L{i:05d}" for i in range(1, N_LOAN + 1)], "customer_id": cid, "segment": seg, "region": reg,
    "amount": amount, "status": status, "default_flag": default, "written_off_flag": written_off,
    "opened_date": opened.strftime("%Y-%m-%d"),
})
os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
loans.to_parquet(os.path.join(HERE, "data", "loans.parquet"), index=False)
cust.to_parquet(os.path.join(HERE, "data", "customers.parquet"), index=False)

# ---------- ground truth (independent of any AWS service) ----------
ref = pd.Timestamp(REF_DATE)
L = loans.copy(); L["od"] = pd.to_datetime(L.opened_date)
wavg = lambda d: float((d.amount * d.default_flag).sum() / d.amount.sum())
exposure = lambda d: float(d[d.written_off_flag == 0].amount.sum())
recent_open = L[(L.status == "OPEN") & (L.od > ref - pd.DateOffset(months=12)) & (L.od <= ref)]
active = set(recent_open.customer_id)
naive_active = set(L[L.status == "OPEN"].customer_id)
gold = set(cust[cust.tier == "GOLD"].customer_id)
top = L.groupby("region").size().sort_values(ascending=False)
big = L.loc[L.amount.idxmax()]
gt = {
 "ref_date": REF_DATE,
 "Q1": {"type": "plain", "q": "How many loans are there in total?", "answer": int(len(L))},
 "Q2": {"type": "plain", "q": "What is the sum of the amount of all loans in region EMEA?", "answer": float(L[L.region == "EMEA"].amount.sum())},
 "Q3": {"type": "plain", "q": "How many customers have tier GOLD?", "answer": int((cust.tier == "GOLD").sum())},
 "Q4": {"type": "plain", "q": "Which 3 regions have the most loans (by number of loans), in descending order?", "answer": list(top.index[:3])},
 "Q5": {"type": "plain", "q": "What is the sum of the amount of loans with status CLOSED?", "answer": float(L[L.status == "CLOSED"].amount.sum())},
 "Q6": {"type": "plain", "q": "Which loan has the largest amount, and what is that amount?", "answer": {"loan_id": big.loan_id, "amount": float(big.amount)}},
 "Q7": {"type": "rule", "rule": "R1", "q": "What is the average default risk of the RETAIL segment?", "answer": wavg(L[L.segment == "RETAIL"]), "naive": float(L[L.segment == "RETAIL"].default_flag.mean())},
 "Q8": {"type": "rule", "rule": "R1", "q": "What is the average default risk of the loan portfolio in region NA?", "answer": wavg(L[L.region == "NA"]), "naive": float(L[L.region == "NA"].default_flag.mean())},
 "Q9": {"type": "rule", "rule": "R2", "q": "What is the total exposure of the CORPORATE segment?", "answer": exposure(L[L.segment == "CORPORATE"]), "naive": float(L[L.segment == "CORPORATE"].amount.sum())},
 "Q10": {"type": "rule", "rule": "R2", "q": "What is the total exposure in region APAC?", "answer": exposure(L[L.region == "APAC"]), "naive": float(L[L.region == "APAC"].amount.sum())},
 "Q11": {"type": "rule", "rule": "R3", "q": f"How many active customers are there (reference date {REF_DATE})?", "answer": len(active), "naive": len(naive_active)},
 "Q12": {"type": "rule", "rule": "R3", "q": f"How many GOLD-tier customers are active customers (reference date {REF_DATE})?", "answer": len(active & gold), "naive": len(naive_active & gold)},
}
save_result("ground_truth.json", gt)
print(json.dumps({k: (v["answer"], v.get("naive")) for k, v in gt.items() if k.startswith("Q")}, indent=1))
