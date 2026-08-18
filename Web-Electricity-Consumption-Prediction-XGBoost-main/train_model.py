# ==========================================================
# ELECTRICITY CONSUMPTION PREDICTION
# USING XGBOOST
# ==========================================================
# MODEL TRAINING AND DATA PREPARATION FOR DJANGO WEB APP
# ==========================================================

# ----------------------------------------------------------
# 1. IMPORT LIBRARIES
# ----------------------------------------------------------

import os
import joblib
import pandas as pd
import numpy as np

from xgboost import XGBRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ----------------------------------------------------------
# 2. FILE PATHS
# ----------------------------------------------------------

DATASET_PATH = "smart_meter_data.csv"

MODEL_PATH = "electricity_model.pkl"
FEATURES_PATH = "features.pkl"
EVALUATION_PATH = "evaluation_data.pkl"


# ----------------------------------------------------------
# 3. REQUIRED COLUMNS
# ----------------------------------------------------------

required_columns = [
    "Timestamp",
    "Temperature",
    "Humidity",
    "Wind_Speed",
    "Avg_Past_Consumption",
    "Electricity_Consumed"
]


# ----------------------------------------------------------
# 4. LOAD DATASET
# ----------------------------------------------------------

print("\n==============================================")
print(" ELECTRICITY CONSUMPTION PREDICTION")
print(" XGBOOST MODEL TRAINING")
print("==============================================")

print("\nLoading dataset...")

if not os.path.exists(DATASET_PATH):
    raise FileNotFoundError(
        f"Dataset not found: {DATASET_PATH}"
    )

df = pd.read_csv(DATASET_PATH)

print("Dataset loaded successfully!")


# ----------------------------------------------------------
# 5. VALIDATE DATASET COLUMNS
# ----------------------------------------------------------

missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        "\nMissing required columns: "
        + ", ".join(missing_columns)
    )

print("\nRequired columns verified successfully.")


# ----------------------------------------------------------
# 6. DISPLAY DATASET INFORMATION
# ----------------------------------------------------------

print("\n========== DATASET INFORMATION ==========")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Columns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df[required_columns].isnull().sum())


# ----------------------------------------------------------
# 7. HANDLE MISSING VALUES
# ----------------------------------------------------------

if df[required_columns].isnull().sum().sum() > 0:

    print("\nMissing values detected.")

    df = df.dropna(
        subset=required_columns
    )

    print("Rows containing missing values removed.")

else:

    print("\nNo missing values found.")


# ----------------------------------------------------------
# 8. CONVERT TIMESTAMP
# ----------------------------------------------------------

print("\nConverting Timestamp...")

df["Timestamp"] = pd.to_datetime(
    df["Timestamp"],
    errors="coerce"
)

df = df.dropna(
    subset=["Timestamp"]
)

df = df.sort_values(
    "Timestamp"
).reset_index(drop=True)

print("Timestamp conversion completed.")


# ----------------------------------------------------------
# 9. FEATURE ENGINEERING
# ----------------------------------------------------------

print("\nPerforming feature engineering...")

df["Year"] = df["Timestamp"].dt.year
df["Month"] = df["Timestamp"].dt.month
df["Day"] = df["Timestamp"].dt.day
df["Hour"] = df["Timestamp"].dt.hour
df["Minute"] = df["Timestamp"].dt.minute
df["DayOfWeek"] = df["Timestamp"].dt.dayofweek

print("Feature engineering completed.")


# ----------------------------------------------------------
# 10. SELECT FEATURES AND TARGET
# ----------------------------------------------------------

features = [
    "Temperature",
    "Humidity",
    "Wind_Speed",
    "Avg_Past_Consumption",
    "Year",
    "Month",
    "Day",
    "Hour",
    "Minute",
    "DayOfWeek"
]

X = df[features]

y = df["Electricity_Consumed"]


# ----------------------------------------------------------
# 11. CHRONOLOGICAL TRAIN-TEST SPLIT
# ----------------------------------------------------------

print("\nPerforming chronological train-test split...")

split_index = int(
    len(df) * 0.8
)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print(
    "\nTraining Records:",
    len(X_train)
)

print(
    "Testing Records:",
    len(X_test)
)


# ----------------------------------------------------------
# 12. CREATE XGBOOST MODEL
# ----------------------------------------------------------

print("\nCreating XGBoost model...")

model = XGBRegressor(
    n_estimators=200,
    learning_rate=0.05,
    max_depth=6,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)


# ----------------------------------------------------------
# 13. TRAIN MODEL
# ----------------------------------------------------------

print("\nTraining XGBoost model...")

model.fit(
    X_train,
    y_train
)

print("Model training completed!")


# ----------------------------------------------------------
# 14. MAKE PREDICTIONS
# ----------------------------------------------------------

print("\nGenerating test predictions...")

y_pred = model.predict(
    X_test
)

print(
    "Predictions generated successfully."
)


# ----------------------------------------------------------
# 15. MODEL EVALUATION
# ----------------------------------------------------------

mae = mean_absolute_error(
    y_test,
    y_pred
)

mse = mean_squared_error(
    y_test,
    y_pred
)

rmse = np.sqrt(
    mse
)

r2 = r2_score(
    y_test,
    y_pred
)


# ----------------------------------------------------------
# 16. DISPLAY MODEL PERFORMANCE
# ----------------------------------------------------------

print("\n==============================================")
print(" MODEL PERFORMANCE")
print("==============================================")

print(
    "Mean Absolute Error (MAE) :",
    round(mae, 4)
)

print(
    "Mean Squared Error (MSE)  :",
    round(mse, 4)
)

print(
    "Root Mean Squared Error   :",
    round(rmse, 4)
)

print(
    "R2 Score                  :",
    round(r2, 4)
)

print("==============================================")


# ----------------------------------------------------------
# 17. ACTUAL VS PREDICTED DATA
# ----------------------------------------------------------

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

print("\n========== ACTUAL VS PREDICTED ==========")

print(
    results.head(10)
)


# ----------------------------------------------------------
# 18. FEATURE IMPORTANCE
# ----------------------------------------------------------

importance = model.feature_importances_

feature_importance = pd.DataFrame({
    "Feature": features,
    "Importance": importance
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
).reset_index(drop=True)

print("\n========== FEATURE IMPORTANCE ==========")

print(
    feature_importance
)


# ----------------------------------------------------------
# 19. PREPARE EVALUATION DATA
# ----------------------------------------------------------

evaluation_data = {

    "metrics": {
        "mae": float(mae),
        "mse": float(mse),
        "rmse": float(rmse),
        "r2": float(r2)
    },

    "actual_vs_predicted": results,

    "feature_importance": feature_importance,

    "dataset_shape": df.shape,

    "training_records": len(X_train),

    "testing_records": len(X_test),

    "total_records": len(df),

    "feature_count": len(features)
}


# ----------------------------------------------------------
# 20. SAVE TRAINED MODEL
# ----------------------------------------------------------

print("\nSaving trained model...")

joblib.dump(
    model,
    MODEL_PATH
)

print(
    f"Model saved as: {MODEL_PATH}"
)


# ----------------------------------------------------------
# 21. SAVE FEATURE LIST
# ----------------------------------------------------------

print("\nSaving feature configuration...")

joblib.dump(
    features,
    FEATURES_PATH
)

print(
    f"Features saved as: {FEATURES_PATH}"
)


# ----------------------------------------------------------
# 22. SAVE EVALUATION DATA
# ----------------------------------------------------------

print("\nSaving evaluation data...")

joblib.dump(
    evaluation_data,
    EVALUATION_PATH
)

print(
    f"Evaluation data saved as: {EVALUATION_PATH}"
)


# ----------------------------------------------------------
# 23. FINAL SUMMARY
# ----------------------------------------------------------

print("\n==============================================")
print(" TRAINING COMPLETED SUCCESSFULLY")
print("==============================================")

print("\nGenerated Files:")

print(
    f"1. {MODEL_PATH}"
)

print(
    f"2. {FEATURES_PATH}"
)

print(
    f"3. {EVALUATION_PATH}"
)

print(
    "\nModel is ready for Django deployment."
)

print("==============================================")