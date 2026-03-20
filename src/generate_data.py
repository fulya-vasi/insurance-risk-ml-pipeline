import pandas as pd
import numpy as np

def generate_insurance_data(n=500, seed=42):
    np.random.seed(seed)

    age = np.random.randint(18, 80, n)
    vehicle_age = np.random.randint(0, 20, n)
    annual_premium = np.random.randint(300, 2500, n)
    claim_history = np.random.poisson(1.2, n)
    policy_type = np.random.choice(["basic", "standard", "premium"], n, p=[0.4, 0.4, 0.2])
    region = np.random.choice(["urban", "suburban", "rural"], n, p=[0.5, 0.3, 0.2])

    df = pd.DataFrame({
        "age": age,
        "vehicle_age": vehicle_age,
        "annual_premium": annual_premium,
        "claim_history": claim_history,
        "policy_type": policy_type,
        "region": region
    })

    risk_score = (
        (df["age"] < 25).astype(int)
        + (df["vehicle_age"] > 12).astype(int)
        + (df["annual_premium"] > 1800).astype(int)
        + (df["claim_history"] >= 2).astype(int)
        + (df["region"] == "urban").astype(int)
        + (df["policy_type"] == "basic").astype(int)
    )

    df["high_risk"] = (risk_score >= 3).astype(int)

    return df
