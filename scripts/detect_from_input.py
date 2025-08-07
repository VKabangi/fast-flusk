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

def predict(domain_name, ttl, ips):
    entropy = calculate_entropy(domain_name)
    length = len(domain_name.replace('.', ''))
    df = pd.DataFrame([{
        'unique_ips': ips,
        'ttl_avg': ttl,
        'entropy': entropy,
        'length': length
    }])
    pred = model.predict(df)[0]
    return "Malicious ⚠️" if pred == 1 else "Benign ✅"

while True:
    domain = input("\n🌐 Domain name (or 'exit'): ")
    if domain.lower() == 'exit':
        break
    try:
        ttl = int(input("TTL: "))
        ips = int(input("Unique IPs: "))
        result = predict(domain, ttl, ips)
        print(f"🛡️  Prediction for {domain}: {result}")
    except:
        print("⚠️ Invalid input. Try again.")
