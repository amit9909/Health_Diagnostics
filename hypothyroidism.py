import pandas as pd
from tkinter import *
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import tkinter as tk
import subprocess

# ✅ Sample data for Hyperthyroidism (10 samples and 10 symptoms)
data = {
    'Weight Loss': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Increased Appetite': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Nervousness': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Sweating': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Rapid Heartbeat': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Hand Tremors': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Fatigue': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Goiter (Swollen Neck)': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Insomnia': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Hair Thinning': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Disease': ['Hyperthyroidism'] * 10
}

# ✅ Convert to DataFrame
df = pd.DataFrame(data)

# ✅ Encode target column
encoder = LabelEncoder()
df['Disease'] = encoder.fit_transform(df['Disease'])

# ✅ Separate features and target
X = df.drop('Disease', axis=1)
y = df['Disease']

# ✅ Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ✅ Train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ✅ Symptom list with Hindi names and village terms
symptom_mapping = {
    'Weight Loss': 'वजन कम होना (बिना कोशिश के वजन घटना)',
    'Increased Appetite': 'भूख बढ़ना (बहुत ज्यादा खाना)',
    'Nervousness': 'घबराहट (असामान्य चिंता)',
    'Sweating': 'अत्यधिक पसीना (बिना किसी कारण के)',
    'Rapid Heartbeat': 'तेजी से दिल की धड़कन (धड़कन असामान्य होना)',
    'Hand Tremors': 'हाथ कांपना (अनियंत्रित कांपना)',
    'Fatigue': 'थकान (जल्दी थक जाना)',
    'Goiter (Swollen Neck)': 'गलगंड (गर्दन में सूजन)',
    'Insomnia': 'अनिद्रा (नींद न आना)',
    'Hair Thinning': 'बालों का पतला होना (बाल झड़ना)'
}

# ✅ Disease info and medicines
disease_info = {
    "Hyperthyroidism": {
        'info_en': "Hyperthyroidism is a condition where the thyroid gland produces too much thyroid hormone, leading to an increased metabolic rate.",
        'info_hi': "हाइपरथायरायडिज्म एक ऐसी स्थिति है जिसमें थायराइड ग्रंथि अधिक मात्रा में हार्मोन का उत्पादन करती है, जिससे चयापचय दर बढ़ जाती है।",
        'medicines': [
            "Anti-thyroid medications (Methimazole, Propylthiouracil) - Reduces thyroid hormone production",
            "Beta-blockers (Propranolol, Atenolol) - Controls heart rate and nervousness",
            "Radioactive iodine therapy - Shrinks thyroid gland size",
            "Surgery (Thyroidectomy) - Removal of thyroid gland in severe cases",
            "Calcium supplements - Prevents bone loss"
        ]
    }
}

# ✅ Initialize predicted disease variable
predicted_disease = None

# ✅ GUI setup
root = Tk()
root.title("Hyperthyroidism Prediction System")
root.geometry("700x700")
root.configure(bg="#f4f4f4")

# ✅ Title Label
title_label = Label(root, text="🦠 Hyperthyroidism Prediction Using Symptoms", font=("Arial", 20, "bold"), bg="#f4f4f4", fg="#333")
title_label.pack(pady=20)

# ✅ Checkbox container
checkbox_frame = Frame(root, bg="#f4f4f4")
checkbox_frame.pack()

# ✅ Store selected symptoms
checkbox_vars = {}
for symptom in symptom_mapping:
    var = IntVar()
    checkbox = Checkbutton(
        checkbox_frame,
        text=f"{symptom} ({symptom_mapping[symptom]})",
        variable=var,
        font=("Arial", 14),
        bg="#f4f4f4",
        fg="#333",
        selectcolor="#f4f4f4"
    )
    checkbox.pack(anchor="w")
    checkbox_vars[symptom] = var

# ✅ Prediction function
def predict():
    global predicted_disease
    
    selected_symptoms = [symptom for symptom, var in checkbox_vars.items() if var.get() == 1]
    
    if len(selected_symptoms) < 4:
        messagebox.showwarning("Warning", "Please select at least **4 symptoms** to make a prediction.")
        return
    
    input_data = [1 if symptom in selected_symptoms else 0 for symptom in symptom_mapping.keys()]
    input_df = pd.DataFrame([input_data], columns=symptom_mapping.keys())

    prediction = model.predict(input_df)[0]
    predicted_disease = encoder.inverse_transform([prediction])[0]

    if predicted_disease in disease_info:
        info_en = disease_info[predicted_disease]['info_en']
        info_hi = disease_info[predicted_disease]['info_hi']

        result_message = f"Predicted Disease: **{predicted_disease}**\n\n"
        result_message += f"🔎 {info_en}\n\n"
        result_message += f"🌍 {info_hi}\n\n"

        messagebox.showinfo("Prediction Result", result_message)

# ✅ Medicine information function
def show_medicine_info():
    if predicted_disease and predicted_disease in disease_info:
        medicines = "\n".join(disease_info[predicted_disease]['medicines'])
        messagebox.showinfo("Medicine Information", f"💊 **Medicines for {predicted_disease}:**\n\n{medicines}")
    else:
        messagebox.showwarning("Warning", "Please predict the disease first.")

# ✅ Predict Button
predict_button = Button(root, text="🔍 Predict", command=predict, font=("Arial", 16, "bold"), bg="#4CAF50", fg="white", padx=20, pady=10)
predict_button.pack(pady=10)

# ✅ Medicine Info Button
medicine_button = Button(root, text="💊 Check Medicines", command=show_medicine_info, font=("Arial", 16, "bold"), bg="#2196F3", fg="white", padx=20, pady=10)
medicine_button.pack(pady=10)

# ✅ Doctor Consultation Button
def consult_doctor():
    try:
        subprocess.Popen(["python", "appointment.py"])
    except Exception as e:
        messagebox.showerror("Error", f"Failed to open appointment window: {e}")

consult_button = Button(root, text="👨‍⚕️ Consult Doctor", command=consult_doctor, font=("Arial", 16, "bold"), bg="#FF5722", fg="white", padx=20, pady=10)
consult_button.pack(pady=10)

# ✅ Run the GUI
root.mainloop()
