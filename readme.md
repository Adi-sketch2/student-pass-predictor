# 🎓 Student Pass/Fail Prediction using Logistic Regression

## 📌 Overview

This project predicts whether a student will **PASS or FAIL** based on academic and behavioral features using **Logistic Regression**.
It is built using a real-world dataset and deployed as a simple web application using Flask.

---

## 🚀 Features

* Predicts student performance (Pass/Fail)
* Uses real dataset (Kaggle)
* Clean feature selection
* Logistic Regression model
* Web interface using Flask
* Real-time prediction from user input

---

## 🧠 Machine Learning Approach

* **Algorithm Used:** Logistic Regression
* **Problem Type:** Classification
* **Target Variable:** Pass (1) / Fail (0)

### 📊 Features Used:

* Study Time
* Failures
* Absences
* G1 (First Period Grade)
* G2 (Second Period Grade)

---

## ⚙️ How It Works

1. Dataset is loaded and preprocessed
2. A new column `pass` is created:

   * `1` → Pass (G3 ≥ 10)
   * `0` → Fail (G3 < 10)
3. Data is split into training and testing sets
4. Logistic Regression model is trained
5. Model predicts Pass/Fail based on user input

---

## 📈 Model Performance

* Accuracy: ~90%

---

## 💻 Tech Stack

* Python
* Pandas
* Scikit-learn
* Flask
* HTML/CSS

---

## 🖥️ How to Run

### 1️⃣ Clone the repository

```bash
git clone <your-repo-link>
cd student-pass-predictor
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the app

```bash
python app.py
```

### 4️⃣ Open in browser

```
http://127.0.0.1:5000/
```

---

## ⚠️ Limitations

* The model gives higher importance to previous grades (G1, G2), which can dominate predictions
* Performance depends on dataset quality
* Limited feature engineering (kept simple for interpretability)

---

## 🔮 Future Improvements

* Add better UI design
* Deploy application online
* Use advanced models (Random Forest, XGBoost)
* Improve feature engineering

---

## 👨‍💻 Author

* Aaditya Bhatt

---

## ⭐ Conclusion

This project demonstrates a complete machine learning pipeline — from data preprocessing to model deployment — using a simple and interpretable approach.

---
