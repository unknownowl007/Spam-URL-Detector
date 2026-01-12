import joblib
import re

# Load the 81% accuracy brain
model = joblib.load("model/phishing_model.pkl")

def extract_features(url):
    url = str(url).lower()
    brands = ['google', 'facebook', 'microsoft', 'amazon', 'apple', 'netflix', 'instagram']
    return [[
        len(url),
        url.count('.'),
        url.count('-'),
        url.count('/'),
        1 if "//" in url[7:] else 0,
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,
        1 if url.startswith('https') else 0,
        sum(c.isdigit() for c in url) / len(url) if len(url) > 0 else 0,
        1 if any(word in url for word in ['login', 'verify', 'bank', 'secure', 'update']) else 0,
        1 if any(brand in url for brand in brands) else 0
    ]]

print("--- Phishing Link Detector ---")
while True:
    test_url = input("\nEnter a URL to check (or 'exit' to quit): ")
    if test_url.lower() == 'exit':
        break
    
    features = extract_features(test_url)
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0] # Confidence score
    
    result = "🚨 PHISHING / SPAM" if prediction == 1 else "✅ LEGITIMATE / SAFE"
    confidence = probability[1] if prediction == 1 else probability[0]
    
    print(f"Result: {result}")
    print(f"Confidence: {confidence*100:.2f}%")
    