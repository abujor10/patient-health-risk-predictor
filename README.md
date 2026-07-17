# 🛡️ Patient Health Risk Predictor

This is a simple but practical Machine Learning web app that checks if a patient is at risk (Low vs. High Risk) based on two clinical inputs: **Age** and **Systolic Blood Pressure**.
Instead of keeping my model trapped inside a Jupyter Notebook, I wanted to build something interactive that actually works in a browser.
---

🧠 Why I Built This & What I Learned

Since I am preparing for real-world software engineering, I wanted to understand how machine learning models actually transition from code to production. Here is what I learned and built:

#1. Training a Real Classifier
I used a **Random Forest Classifier** to learn patterns from a small set of patient data. To make sure the model fits well without memorizing, I tweaked the estimators (`n_estimators=15`) in Python.

### 2. Saving the Model (No More Retraining!)
One of my biggest learnings was **Model Serialization**. In real apps, you don't retrain the model every time a user visits your website. 
* I used a library called `joblib` to save my trained model into a single file: `model.pkl`.
* Now, when the app loads, it just reads this lightweight file instantly. It's incredibly fast!

### 3. Building the Web UI
I used **Streamlit** to quickly build a clean, interactive front-end. I created sliders so users can play around with patient age and blood pressure, and added a simple button that triggers the saved model to make an instant prediction.

---

## 📂 What's Inside This Repository

* `train_model.py` – The Python script I wrote to train the Random Forest model and save it.
* `model.pkl` – The saved/serialized machine learning model (binary file).
* `app.py` – The Streamlit script that loads `model.pkl` and runs the web app interface.

---

## 🤝 A Note on My Learning Process (with AI)

I believe in using modern tools to accelerate my growth. During this project:
* I used AI as an active pair programmer and debugging assistant.
* It helped me understand environment setups, troubleshoot terminal errors, and refine my deployment workflows.
* Rather than blindly copying code, I used it to break down concepts like **Model Serialization** and learn how things actually work under the hood.
