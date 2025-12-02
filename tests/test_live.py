import requests

# REPLACE THIS with your actual Render URL
url = "https://mlops-test-5fda.onrender.com/predict"

payload = {
    "f0": 0.5,
    "f1": 1.2,
    "f2": 0.3,
    "f3": 0.9,
    "f4": 0.1
}

print(f"🚀 Sending request to {url}...")
try:
    response = requests.post(url, json=payload)
    print("✅ Status Code:", response.status_code)
    print("🔮 Prediction:", response.json())
except Exception as e:
    print("❌ Error:", e)