import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.read_csv("dataset/disease_dataset.csv")

X = data.drop("disease", axis=1)
y = data["disease"]

model = RandomForestClassifier()

model.fit(X, y)

with open("models/disease_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model Trained Successfully")