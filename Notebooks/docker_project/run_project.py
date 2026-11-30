import joblib
import pandas as pd
from sklearn.metrics import confusion_matrix

model = joblib.load("model.joblib")
test = pd.read_csv("test.csv")

X_test = test.drop(columns=["label"])
y_test = test["label"]

predictions = model.predict(X_test)
matrix = confusion_matrix(y_test, predictions, labels=[0, 1])

cm_df = pd.DataFrame(
    matrix,
    index=["Actual 0 (Clean)", "Actual 1 (Noisy)"],
    columns=["Predicted 0", "Predicted 1"]
)
print("Confusion Matrix on held-out test set:")
print(cm_df)
