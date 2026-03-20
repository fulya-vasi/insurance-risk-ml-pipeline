import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def train_risk_model(df):
    df_model = df.copy()

    df_model = pd.get_dummies(df_model, columns=["policy_type", "region"], drop_first=True)

    X = df_model.drop("high_risk", axis=1)
    y = df_model["high_risk"]

    model = RandomForestClassifier(random_state=42)
    model.fit(X, y)

    df_model["prediction"] = model.predict(X)

    return model, df_model
