from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

with open("accuracy.txt", "r") as f:
    accuracy = float(f.read())

@app.route('/')
def home():
    return render_template('index.html', accuracy=round(accuracy*100, 2))

@app.route('/predict', methods=['POST'])
def predict():
    values = [float(x) for x in request.form.values()]
    final = np.array([values])
    final_scaled = scaler.transform(final)

    prediction = model.predict(final_scaled)

    return render_template('index.html',
                           prediction_text=f"Recommended Crop: {prediction[0]}",
                           accuracy=round(accuracy*100, 2))

if __name__ == "__main__":
    app.run(debug=True)