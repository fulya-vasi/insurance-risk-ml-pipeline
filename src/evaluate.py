def print_risk_summary(df):
    print("\nRisikozusammenfassung:")
    print(df["prediction"].value_counts())

    print("\nDurchschnittswerte nach Vorhersage:")
    print(
        df.groupby("prediction")[["annual_premium", "claim_history", "vehicle_age"]]
        .mean()
        .round(2)
    )
