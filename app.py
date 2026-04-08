from flask import Flask, render_template, request
import pickle
import pandas as pd
import os

app = Flask(__name__)

# Load trained model
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input values safely
        studytime = int(request.form.get('studytime', 0))
        failures = int(request.form.get('failures', 0))
        absences = int(request.form.get('absences', 0))
        G1 = int(request.form.get('G1', 0))
        G2 = int(request.form.get('G2', 0))

        # Create DataFrame (IMPORTANT for correct prediction)
        sample = pd.DataFrame([[studytime, failures, absences, G1, G2]],
                              columns=['studytime', 'failures', 'absences', 'G1', 'G2'])

        # Prediction
        prediction = model.predict(sample)

        # Output result
        result = "PASS " if prediction[0] == 1 else "FAIL "

        return render_template('index.html', prediction_text=result)

    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {str(e)}")

# Deployment-friendly run
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)