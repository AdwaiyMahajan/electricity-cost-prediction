import pandas as pd
import joblib
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error
import numpy as np

from src.data_preprocessing import preprocess_data

df = pd.read_csv("data/electricity_cost_dataset.csv")

X, scaler, columns = preprocess_data(df, training=True)
y = df["electricity cost"]

x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(

    n_estimators=200,

    random_state=42

)
model.fit(x_train, y_train)

y_pred = model.predict(x_test)

print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, y_pred)))
importance_df = pd.DataFrame({

    "Feature": X.columns,

    "Importance": model.feature_importances_

})

print(

    importance_df.sort_values(

        by="Importance",

        ascending=False

    )

)

# save model
joblib.dump(model, "models/model.pkl")

# save scaler + columns
with open("models/scaler.pkl", "wb") as f:
    pickle.dump((scaler, columns), f)