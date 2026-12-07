
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score,
    ConfusionMatrixDisplay
)

# --------------------------------
# STEP 1: Load cleaned dataset
# --------------------------------

data = pd.read_csv("data/pump_sensor_cleaned.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", data.shape)


# --------------------------------
# STEP 2: Select sensor features
# --------------------------------

sensor_columns = [
    "Temperature",
    "Vibration",
    "Pressure",
    "RPM",
    "Flow_Rate",
    "Motor_Current"
]

X = data[sensor_columns]

# Actual simulated fault labels for evaluation only
y = (data["Fault_Type"] != "Normal").astype(int)


# --------------------------------
# STEP 3: Split dataset
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# --------------------------------
# STEP 4: Create Isolation Forest
# --------------------------------

model = IsolationForest(
    n_estimators=100,
    contamination=0.30,
    random_state=42
)


# --------------------------------
# STEP 5: Train the model
# --------------------------------

model.fit(X_train)

print("\nModel training completed!")


# --------------------------------
# STEP 6: Predict anomalies
# --------------------------------

predictions = model.predict(X_test)

# Isolation Forest:
#  1  = Normal
# -1  = Anomaly

predicted_labels = (predictions == -1).astype(int)


# --------------------------------
# STEP 7: Evaluate model
# --------------------------------

print("\nMODEL EVALUATION")
print("----------------")

print(
    "Accuracy:",
    round(accuracy_score(y_test, predicted_labels) * 100, 2),
    "%"
)

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        predicted_labels,
        target_names=["Normal", "Anomaly"],
        zero_division=0
    )
)


# --------------------------------
# STEP 8: Confusion Matrix
# --------------------------------

cm = confusion_matrix(
    y_test,
    predicted_labels,
    labels=[0, 1]
)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Normal", "Anomaly"]
)

display.plot(cmap="Blues")

plt.title("Isolation Forest Confusion Matrix")
plt.tight_layout()
plt.savefig("results/ml_confusion_matrix.png")
plt.show()


# --------------------------------
# STEP 9: Save predictions
# --------------------------------

results = X_test.copy()

results["Actual_Status"] = y_test.map({
    0: "Normal",
    1: "Anomaly"
})

results["Predicted_Status"] = [
    "Anomaly" if value == 1 else "Normal"
    for value in predicted_labels
]

results.to_csv(
    "results/ml_anomaly_predictions.csv",
    index=False
)


# --------------------------------
# STEP 10: Final summary
# --------------------------------

print("\nANOMALY DETECTION SUMMARY")
print("-------------------------")

print("Test readings:", len(X_test))

print(
    "Detected anomalies:",
    int((predicted_labels == 1).sum())
)

print("\nMachine Learning analysis completed!")
print("Predictions saved successfully!")
