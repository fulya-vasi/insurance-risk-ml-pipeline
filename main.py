from src.generate_data import generate_insurance_data
from src.storage import save_to_sqlite
from src.train_model import train_risk_model
from src.export import export_predictions
from src.evaluate import print_risk_summary

def main():
    print("Erzeuge Versicherungsdaten...")
    df = generate_insurance_data()

    print(df.head())

    print("Speichere Daten in SQLite...")
    save_to_sqlite(df)

    print("Trainiere ML-Modell...")
    model, df_model = train_risk_model(df)

    export_predictions(df_model)
    print_risk_summary(df_model)

    print(df_model[["age", "vehicle_age", "annual_premium", "claim_history", "high_risk", "prediction"]].head())

    print("Fertig! Datenbank erstellt und Modell trainiert.")

if __name__ == "__main__":
    main()
