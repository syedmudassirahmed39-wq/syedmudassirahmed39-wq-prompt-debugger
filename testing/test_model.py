import os, sys, joblib, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE)

from text_normalizer import normalize

vec, model = joblib.load(os.path.join(BASE, "model", "intent_model.pkl"))
test = pd.read_csv(os.path.join(BASE, "data", "test_data.csv"))

correct = 0
for _, r in test.iterrows():
    p = model.predict(vec.transform([normalize(r["text"])]))[0]
    correct += (p == r["label"])

print("Accuracy:", (correct / len(test)) * 100)
