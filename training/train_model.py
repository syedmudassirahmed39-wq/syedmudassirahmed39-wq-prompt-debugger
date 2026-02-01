import os, joblib, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = pd.read_csv(os.path.join(BASE, "data", "training_data.csv"))

X, y = data["text"], data["label"]

vec = TfidfVectorizer()
Xv = vec.fit_transform(X)

model = LogisticRegression(max_iter=1000)
model.fit(Xv, y)

joblib.dump((vec, model), os.path.join(BASE, "model", "intent_model.pkl"))
print("✅ Model trained")
