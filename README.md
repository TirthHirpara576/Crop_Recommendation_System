# 🌱 Crop Recommendation System

A Machine Learning based web application that recommends the most suitable crop to grow based on various soil and environmental parameters.

## 🚀 Features

- **Predictive Analytics:** Uses an ML model to predict the best crop based on specific features.
- **Interactive UI:** A simple and intuitive web interface using sliders to input parameters.
- **High Accuracy:** Employs an ensemble learning technique (BaggingClassifier with Decision Trees) to deliver highly accurate recommendations.

## 🛠️ Technology Stack

- **Backend:** Python, Flask
- **Machine Learning:** Scikit-learn, Pandas, NumPy
- **Frontend:** HTML, CSS (Vanilla)
- **Model:** Bagging Classifier (with Decision Tree base estimator)

## 📊 Dataset Parameters

The system takes the following parameters into consideration:
- **Nitrogen (N):** Ratio of Nitrogen content in soil (kg/ha)
- **Phosphorus (P):** Ratio of Phosphorus content in soil (kg/ha)
- **Potassium (K):** Ratio of Potassium content in soil (kg/ha)
- **Temperature:** Temperature in degree Celsius (°C)
- **Humidity:** Relative humidity in %
- **pH:** pH value of the soil
- **Rainfall:** Rainfall in mm

## ⚙️ Setup and Installation

### 1. Clone the repository
```bash
git clone https://github.com/TirthHirpara576/Crop_Recommendation_System.git
cd Crop_Recommendation_System
```

### 2. Create a Virtual Environment (Optional but recommended)
```bash
python -m venv crop_venv
crop_venv\Scripts\activate  # On Windows
# source crop_venv/bin/activate  # On macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```
*Note: You can also use the `setup_and_run.ps1` script if you are on Windows to automatically create the virtual environment and start the app.*

### 5. Access the Web App
Open your web browser and navigate to:
```
http://127.0.0.1:5000/
```

## 🧠 Model Training (Optional)
If you wish to retrain the model with new data or update the existing model:
1. Ensure the required dataset is present (the script downloads it automatically if missing).
2. Run the `model.py` script:
```bash
python model.py
```
This will generate `model.pkl`, `scaler.pkl`, and `accuracy.txt`.
