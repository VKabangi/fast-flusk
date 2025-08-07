import streamlit as st
import pandas as pd
import joblib
import math
from collections import Counter
import os
import dns.resolver

# Load trained model
model_path = os.path.join(os.path.dirname(__file__), '../model/domain_detector.pkl')
model = joblib.load(model_path)

# Calculate entropy
def calculate_entropy(domain):
    domain = domain.replace('.', '')
    p, lns = Counter(domain), float(len(domain))
    return -sum(count / lns * math.log2(count / lns) for count in p.values())

# Get TTL and unique IPs via DNS
def get_dns_features(domain):
    try:
        answers = dns.resolver.resolve(domain, 'A')
        ttl = answers.rrset.ttl
        ips = {rdata.address for rdata in answers}
        return ttl, len(ips)
    except Exception as e:
        st.error(f"DNS lookup failed for '{domain}': {e}")
        return None, None

# Predict domain label
def predict(domain):
    ttl, ip_count = get_dns_features(domain)

    # Force fallback if DNS fails
    if ttl is None or ip_count is None:
        st.warning("⚠️ DNS lookup failed — using fallback values for TTL and IPs.")
        ttl, ip_count = 0, 0  # fallback

    entropy = calculate_entropy(domain)
    length = len(domain.replace('.', ''))

    df = pd.DataFrame([{
        'unique_ips': ip_count,
        'ttl_avg': ttl,
        'entropy': entropy,
        'length': length
    }])

    prediction = model.predict(df)[0]
    return "Malicious ⚠️" if prediction == 1 else "Benign ✅"


# Streamlit UI
st.title("🛡️ Domain Threat Detector (Auto)")

domain_input = st.text_input("🔍 Enter domain (e.g. badflux1.com)")

if st.button("Analyze"):
    if domain_input:
        result = predict(domain_input)
        st.success(f"Prediction: {result}")
    else:
        st.warning("Please enter a domain.")
