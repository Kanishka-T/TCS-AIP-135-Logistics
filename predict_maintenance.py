import pandas as pd
from sklearn.ensemble import IsolationForest

def run_prediction():
    print("?? Running Machine Learning Model...")
    
    # 1. Load the cleaned data we created in the last step
    try:
        df = pd.read_csv("cleaned_fleet_data.csv")
    except FileNotFoundError:
        print("? Error: Could not find 'cleaned_fleet_data.csv'. Run clean_data.py first.")
        return

    # 2. Prepare the model (Isolation Forest is great for finding 'weird' data)
    # We look at 'temp' and 'id' to find anomalies
    model = IsolationForest(contamination=0.2, random_state=42)
    
    # 3. Train the model on temperatures
    df['anomaly_score'] = model.fit_predict(df[['temp']])
    
    # -1 means Anomaly (Danger), 1 means Normal
    df['maintenance_required'] = df['anomaly_score'].apply(lambda x: 'YES' if x == -1 else 'NO')

    # 4. Save the predictions to a final file
    df.to_csv("final_delivery_insights.csv", index=False)
    
    print("--- PREDICTION RESULTS ---")
    print(df[['id', 'temp', 'maintenance_required']])
    print("---")
    print("? Success! Predictions saved to 'final_delivery_insights.csv'")

if __name__ == "__main__":
    run_prediction()