import numpy as np
import pandas as pd
import gdown
import pickle

from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import BaggingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Download datasetpy -3.10 model.py
file_id = '1VE-dcbMLjZfmViFTTInvYS8CqWg37jmE'
url = f'https://drive.google.com/uc?id={file_id}'
output = 'data.csv'
gdown.download(url, output, quiet=False)

df = pd.read_csv(output)

# Clean data
df = df.drop(['Unnamed: 8', 'Unnamed: 9'], axis=1)
df = df.rename(columns={'Nitrogen': 'nitrogen'})

# Features
X = df[["nitrogen", "phosphorus", "potassium", "temperature","humidity","ph","rainfall"]]
y = df["label"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=44)

# Scaling
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# Model
model = BaggingClassifier(DecisionTreeClassifier(), n_estimators=10, random_state=42)
model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Save accuracy
with open("accuracy.txt", "w") as f:
    f.write(str(accuracy))

# Save model
pickle.dump(model, open('model.pkl', 'wb'))
pickle.dump(sc, open('scaler.pkl', 'wb'))

print("Model saved successfully!")