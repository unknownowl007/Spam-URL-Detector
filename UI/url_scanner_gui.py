import tkinter as tk
from tkinter import messagebox, simpledialog
import joblib
import re

# 1. LOAD THE TRAINED BRAIN
try:
    model = joblib.load("model/phishing_model.pkl")
except:
    print("Error: Could not find phishing_model.pkl in the model folder.")

# 2. THE 83.43% FEATURE ENGINE (Must match your training exactly)
def extract_features(url):
    url = str(url).lower()
    brands = ['google', 'facebook', 'microsoft', 'amazon', 'apple', 'netflix', 'instagram', 'paypal', 'ebay', 'walmart', 'outlook']
    dots = url.count('.')
    subdomains = dots - 1 if dots > 1 else 0
    
    return [[
        len(url), url.count('.'), url.count('-'), url.count('/'),
        url.count('@'), url.count('?'), url.count('_') + url.count('%'),
        subdomains, 1 if "//" in url[7:] else 0,
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,
        1 if url.startswith('https') else 0,
        sum(c.isdigit() for c in url) / len(url) if len(url) > 0 else 0,
        1 if any(word in url for word in ['login', 'verify', 'bank', 'secure', 'update', 'support', 'service']) else 0,
        1 if any(brand in url for brand in brands) else 0,
        1 if any(url.endswith(ext) for ext in ['.php', '.html', '.aspx', '.exe']) else 0
    ]]

def run_scanner():
    # Hide the main tiny window
    root = tk.Tk()
    root.withdraw()

    while True:
        # 1. POP-UP TO ENTER URL
        user_url = simpledialog.askstring("URL Scanner", "Enter the URL to scan:", parent=root)
        
        # If user clicks cancel or enters nothing
        if user_url is None:
            break
        
        if user_url.strip() == "":
            messagebox.showwarning("Warning", "Please enter a valid URL.")
            continue

        # 2. PROCESS AND PREDICT
        features = extract_features(user_url)
        prediction = model.predict(features)[0]
        prob = model.predict_proba(features)[0]
        confidence = prob[1] if prediction == 1 else prob[0]

        # 3. SHOW RESULT POP-UP
        if prediction == 1:
            result_text = f"🚨 PHISHING DETECTED!\n\nURL: {user_url}\nConfidence: {confidence*100:.2f}%"
            messagebox.showerror("Scan Result", result_text)
        else:
            result_text = f"✅ URL APPEARS SAFE\n\nURL: {user_url}\nConfidence: {confidence*100:.2f}%"
            messagebox.showinfo("Scan Result", result_text)

        # 4. ASK TO CONTINUE OR CLOSE
        answer = messagebox.askyesno("Continue?", "Would you like to scan another URL?")
        if not answer:
            break

    root.destroy()
    print("Scanner closed.")

if __name__ == "__main__":
    run_scanner()