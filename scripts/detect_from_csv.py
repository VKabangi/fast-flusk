import pandas as pd
import joblib
import math
from collections import Counter
import os

model_path = os.path.join(os.path.dirname(__file__), '../model/domain_detector.pkl')
model = joblib.load(model_path)

def calculate_entropy(domain):
    domain = domain.replace('.', '')
    p, lns = Counter(domain), float(len(domain))
    return -sum(count / lns * math.log2(count / lns) for count in p.values())

df = pd.read_csv(os.path.join(os.path.dirname(__file__), '../data/domains.csv'))
df['entropy'] = df['domain'].apply(calculate_entropy)
df['length'] = df['domain'].apply(lambda d: len(d.replace('.', '')))

X = df[['unique_ips', 'ttl_avg', 'entropy', 'length']]
df['prediction'] = model.predict(X)
df['prediction_label'] = df['prediction'].map({0: 'Benign ✅', 1: 'Malicious ⚠️'})

print(df[['domain', 'prediction_label']])
df.to_csv(os.path.join(os.path.dirname(__file__), '../data/predicted_domains.csv'), index=False)
print("\n✅ Results saved to predicted_domains.csv")
