import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os

# Set the project directory
project_dir = "c:/Users/91720/OneDrive/Desktop/pcos_project"
os.chdir(project_dir)

# Load dataset with all features
data = pd.read_csv("pcos.csv")

# Define features (excluding PCOS target column)
# Option 1: Use only original 4 features (backward compatible)
original_features = ['Age', 'BMI', 'Cycle_Length', 'Weight']

# Option 2: Use all available features
all_features = ['Age', 'BMI', 'Cycle_Length', 'Weight', 'Height', 
                'Irregular_Periods', 'Missed_Periods', 'Excess_Hair', 
                'Acne', 'Hair_Loss', 'Weight_Gain', 'Exercise_Frequency',
                'Junk_Food', 'Sleep_Duration', 'Family_History',
                'Blood_Sugar', 'Insulin', 'LH', 'FSH', 'Thyroid']

# Choose which features to use
# Use original features for backward compatibility with existing models
X = data[original_features]
y = data["PCOS"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scale
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Models
lr = LogisticRegression()
dt = DecisionTreeClassifier()
rf = RandomForestClassifier()

# Train
lr.fit(X_train, y_train)
dt.fit(X_train, y_train)
rf.fit(X_train, y_train)

# Accuracy
print("=" * 50)
print("PCOS Model Training Complete!")
print("=" * 50)
print(f"Logistic Regression Accuracy: {accuracy_score(y_test, lr.predict(X_test)) * 100:.2f}%")
print(f"Decision Tree Accuracy: {accuracy_score(y_test, dt.predict(X_test)) * 100:.2f}%")
print(f"Random Forest Accuracy: {accuracy_score(y_test, rf.predict(X_test)) * 100:.2f}%")
print("=" * 50)

# Save models
joblib.dump(lr, "lr_model.pkl")
joblib.dump(dt, "dt_model.pkl")
joblib.dump(rf, "rf_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("Models saved successfully!")

# Function to train with all features (for future use)
def train_with_all_features():
    """Train models with all available features"""
    X_all = data[all_features]
    y = data["PCOS"]
    
    X_train_all, X_test_all, y_train_all, y_test_all = train_test_split(
        X_all, y, test_size=0.2, random_state=42
    )
    
    scaler_all = StandardScaler()
    X_train_all = scaler_all.fit_transform(X_train_all)
    X_test_all = scaler_all.transform(X_test_all)
    
    lr_all = LogisticRegression()
    dt_all = DecisionTreeClassifier()
    rf_all = RandomForestClassifier()
    
    lr_all.fit(X_train_all, y_train_all)
    dt_all.fit(X_train_all, y_train_all)
    rf_all.fit(X_train_all, y_train_all)
    
    print(f"\nAll Features - Logistic Regression Accuracy: {accuracy_score(y_test_all, lr_all.predict(X_test_all)) * 100:.2f}%")
    print(f"All Features - Decision Tree Accuracy: {accuracy_score(y_test_all, dt_all.predict(X_test_all)) * 100:.2f}%")
    print(f"All Features - Random Forest Accuracy: {accuracy_score(y_test_all, rf_all.predict(X_test_all)) * 100:.2f}%")
    
    # Save all feature models
    joblib.dump(lr_all, "lr_model_all.pkl")
    joblib.dump(dt_all, "dt_model_all.pkl")
    joblib.dump(rf_all, "rf_model_all.pkl")
    joblib.dump(scaler_all, "scaler_all.pkl")
    print("All feature models saved!")

# Uncomment to train with all features:
# train_with_all_features()

