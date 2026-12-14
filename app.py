from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import joblib
import os

app = Flask(__name__)

# Set the project directory
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else "c:/Users/91720/OneDrive/Desktop/pcos_project"
os.chdir(PROJECT_DIR)

# Load models
lr = joblib.load(os.path.join(PROJECT_DIR, "lr_model.pkl"))
dt = joblib.load(os.path.join(PROJECT_DIR, "dt_model.pkl"))
rf = joblib.load(os.path.join(PROJECT_DIR, "rf_model.pkl"))
scaler = joblib.load(os.path.join(PROJECT_DIR, "scaler.pkl"))

# Model accuracy scores (from training)
lr_accuracy = 100.0
dt_accuracy = 100.0
rf_accuracy = 100.0

# CSV file path
csv_path = os.path.join(PROJECT_DIR, "pcos.csv")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    # Basic Details
    age = float(request.form["age"])
    bmi = float(request.form["bmi"])
    weight = float(request.form["weight"])
    height = float(request.form["height"])
    
    # Menstrual Cycle Details
    cycle = float(request.form["cycle"])
    irregular_periods = int(request.form["irregular_periods"])
    missed_periods = int(request.form["missed_periods"])
    
    # Physical Symptoms
    excess_hair = int(request.form["excess_hair"])
    acne = int(request.form["acne"])
    hair_loss = int(request.form["hair_loss"])
    weight_gain = int(request.form["weight_gain"])
    
    # Lifestyle Factors
    exercise_frequency = int(request.form["exercise_frequency"])
    junk_food = int(request.form["junk_food"])
    stress_level = request.form["stress_level"]
    sleep_duration = float(request.form["sleep_duration"])
    family_history = int(request.form["family_history"])
    
    # Medical Parameters (Optional - use default values if not provided)
    blood_sugar = float(request.form["blood_sugar"]) if request.form["blood_sugar"] else 95.0
    insulin = float(request.form["insulin"]) if request.form["insulin"] else 15.0
    lh = float(request.form["lh"]) if request.form["lh"] else 6.0
    fsh = float(request.form["fsh"]) if request.form["fsh"] else 4.5
    thyroid = float(request.form["thyroid"]) if request.form["thyroid"] else 2.5
    
    # Convert stress level to numeric
    stress_mapping = {"Low": 1, "Medium": 2, "High": 3}
    stress_numeric = stress_mapping.get(stress_level, 2)

    # Create DataFrame with proper feature names (like training data)
    # Using original 4 features for prediction (backward compatible)
    input_data = pd.DataFrame([[age, bmi, cycle, weight]], 
                               columns=['Age', 'BMI', 'Cycle_Length', 'Weight'])
    
    # Scale the data
    input_scaled = scaler.transform(input_data)

    lr_pred = lr.predict(input_scaled)[0]
    dt_pred = dt.predict(input_scaled)[0]
    rf_pred = rf.predict(input_scaled)[0]

    # Get prediction probabilities
    lr_prob = lr.predict_proba(input_scaled)[0]
    dt_prob = dt.predict_proba(input_scaled)[0]
    rf_prob = rf.predict_proba(input_scaled)[0]

    # Debug: Print raw probability values
    print(f"Input: age={age}, bmi={bmi}, cycle={cycle}, weight={weight}")
    print(f"LR probabilities: {lr_prob}, pred: {lr_pred}")
    print(f"DT probabilities: {dt_prob}, pred: {dt_pred}")
    print(f"RF probabilities: {rf_prob}, pred: {rf_pred}")

    # Calculate average risk percentage (combining all 3 algorithms)
    avg_risk = (lr_prob[1] + dt_prob[1] + rf_prob[1]) / 3 * 100
    
    # Majority voting for final result
    total_pcos = lr_pred + dt_pred + rf_pred
    if total_pcos >= 2:
        final_result = "PCOS Detected"
    else:
        final_result = "No PCOS"
    
    # Save user input to CSV
    try:
        # Create new row data
        new_row = {
            'Age': age,
            'BMI': bmi,
            'Cycle_Length': cycle,
            'Weight': weight,
            'Height': height,
            'Irregular_Periods': irregular_periods,
            'Missed_Periods': missed_periods,
            'Excess_Hair': excess_hair,
            'Acne': acne,
            'Hair_Loss': hair_loss,
            'Weight_Gain': weight_gain,
            'Exercise_Frequency': exercise_frequency,
            'Junk_Food': junk_food,
            'Stress_Level': stress_level,
            'Sleep_Duration': sleep_duration,
            'Family_History': family_history,
            'Blood_Sugar': blood_sugar,
            'Insulin': insulin,
            'LH': lh,
            'FSH': fsh,
            'Thyroid': thyroid,
            'PCOS': lr_pred  # Using Logistic Regression prediction as target
        }
        
        # Read existing CSV and append new row
        df = pd.read_csv(csv_path)
        new_df = pd.DataFrame([new_row])
        df = pd.concat([df, new_df], ignore_index=True)
        df.to_csv(csv_path, index=False)
        print(f"User data saved to CSV successfully!")
    except Exception as e:
        print(f"Error saving to CSV: {e}")

    return render_template(
        "result.html",
        final_result=final_result,
        final_risk=round(avg_risk, 2),
        final_accuracy=round((lr_accuracy + dt_accuracy + rf_accuracy) / 3, 1),
        lr_prob=round(lr_prob[1] * 100, 2),
        dt_prob=round(dt_prob[1] * 100, 2),
        rf_prob=round(rf_prob[1] * 100, 2),
        # Basic Details
        input_age=age,
        input_bmi=bmi,
        input_weight=weight,
        input_height=height,
        # Menstrual Cycle
        input_cycle=cycle,
        input_irregular=irregular_periods,
        input_missed=missed_periods,
        # Physical Symptoms
        input_excess_hair=excess_hair,
        input_acne=acne,
        input_hair_loss=hair_loss,
        input_weight_gain=weight_gain,
        # Lifestyle
        input_exercise=exercise_frequency,
        input_junk_food=junk_food,
        input_stress=stress_level,
        input_sleep=sleep_duration,
        input_family=family_history,
        # Medical Parameters
        input_blood_sugar=blood_sugar,
        input_insulin=insulin,
        input_lh=lh,
        input_fsh=fsh,
        input_thyroid=thyroid
    )

if __name__ == "__main__":
    app.run(debug=True)

