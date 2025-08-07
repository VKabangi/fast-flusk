# 🧠 Fast-Flux Domain Detection App

A lightweight web app that uses a machine learning model to detect **malicious domains**, particularly those involved in **fast-flux DNS techniques** — a tactic often used by botnets and phishing attacks to evade detection.

Built with [Streamlit](https://streamlit.io) and powered by a trained model, this app allows users to:

- 🔍 Analyze single domains in real-time
- 📤 Upload a CSV file for batch detection
- ⚠️ Get alerts for suspicious DNS behavior

---

## 🚀 Live App

👉 [Click here to launch the app](https://domain-detector-neti.streamlit.app/)  


---

## 📌 How It Works

This app doesn't just look up domain names — it uses machine learning to detect **patterns** in how domains are structured and how they behave on the network.

### ✨ Features Extracted:

| Feature        | Description                                                                 |
|----------------|-----------------------------------------------------------------------------|
| `entropy`      | Measures how random the domain name is (malicious domains are often random) |
| `length`       | Total number of characters in the domain name                               |
| `ttl_avg`      | Average DNS TTL (Time-to-Live); low TTLs are common in fast-flux attacks     |
| `unique_ips`   | Number of unique IPs the domain resolves to — high number = suspicious       |

The model was trained on labeled data (`0 = benign`, `1 = malicious`) and can generalize to new, never-before-seen domains.

---

## 🧪 Example: How the Model Detects Unknown Domains

Even if the model has **never seen** a domain like `weirdexample.biz` during training, it can still detect it as **suspicious or malicious** based on the features it extracts.

For example, a domain may be flagged as malicious if:

- 🧬 The domain name is **unusually random** (high entropy), such as `x9fjk2lq.biz`
- ⏱️ The **TTL (time-to-live)** value is very low (e.g. 30 seconds)
- 🌐 It resolves to **many different IP addresses** over a short time

These are common traits of **fast-flux domains**, which are used by attackers to hide malicious infrastructure by constantly rotating DNS records.

✅ This means the model doesn't rely on a blocklist — it learns patterns that indicate fast-flux or phishing behavior.

---

## 📂 Upload Format (CSV)

To use the batch detection feature, upload a `.csv` file formatted like this:

```csv
domain,unique_ips,ttl_avg,entropy,length
example.com,2,300,2.1,11
fastflux.biz,45,30,4.9,13
