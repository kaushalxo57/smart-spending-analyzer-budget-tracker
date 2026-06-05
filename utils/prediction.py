from sklearn.linear_model import LinearRegression
import numpy as np

def predict_next_expense(df):

    if len(df) < 2:
        return None

    amounts = df["Amount"].values

    X = np.arange(len(amounts)).reshape(-1, 1)
    y = amounts

    model = LinearRegression()
    model.fit(X, y)

    next_value = np.array([[len(amounts)]])
    prediction = model.predict(next_value)

    return round(float(prediction[0]), 2)