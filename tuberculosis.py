import pandas as pd
from tkinter import *
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import tkinter as tk
import subprocess

# ✅ Sample data for Tuberculosis (10 samples and 10 symptoms)
data = {
    'Cough (3 weeks or more)': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Chest Pain': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Weight Loss': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Fever': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Night Sweats': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Fatigue': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Loss of Appetite': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Chills': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Blood in Cough': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Swollen Lymph Nodes': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Disease': ['Tuberculosis'] * 10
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
    'Cough (3 weeks or more)': 'तीन हफ्तों से अधिक खांसी (लगातार खांसी)',
    'Chest Pain': 'छाती में दर्द (दिल के पास दर्द)',
    'Weight Loss': 'वजन घटना (बिना कारण वजन घटना)',
    'Fever': 'बुखार (तेज़ बुखार)',
    'Night Sweats': 'रात में पसीना (रात को पसीना आना)',
    'Fatigue': 'थकान (शरीर में कमजोरी)',
    'Loss of Appetite': 'भूख कम लगना (भोजन में रुचि कम होना)',
    'Chills': 'ठंड लगना (बिना वजह ठंड महसूस होना)',
    'Blood in Cough': 'खांसी में खून आना (खून की उल्टी)',
    'Swollen Lymph Nodes': 'सूजी हुई ग्रंथियां (गांठें बनना)'
}

# ✅ Disease info and medicines
disease_info = {
    'Tuberculosis': {
        'info_en': "Tuberculosis (TB) is a bacterial infection that mainly affects the lungs. It spreads through droplets released when an infected person coughs or sneezes.",
        'info_hi': "क्षय रोग (टीबी) एक जीवाणु संक्रमण है जो मुख्य रूप से फेफड़ों को प्रभावित करता है। यह तब फैलता है जब संक्रमित व्यक्ति खांसता या छींकता है।",
        'medicines': [
            "Rifampin (रिफैंपिन) - 600mg",
            "Isoniazid (आइसोनियाज़िड) - 300mg",
            "Ethambutol (एथम्बुटोल) - 400mg",
            "Pyrazinamide (पाइराजिनामाइड) - 500mg"
        ]
    }
}

# ✅ Initialize predicted disease variable
predicted_disease = None

# ✅ GUI setup
root = Tk()
root.title("Tuberculosis Prediction System")
root.geometry("700x700")
root.configure(bg="#f4f4f4")

# ✅ Title Label
title_label = Label(root, text="🫁 Tuberculosis Prediction Using Symptoms", font=("Arial", 20, "bold"), bg="#f4f4f4", fg="#333")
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

# ✅ Purchase Medicine Button
def open_medical_store():
    try:
        subprocess.Popen(["python", "store.py"])
    except Exception as e:
        messagebox.showerror("Error", f"Failed to open medical store: {e}")

purchase_button = Button(root, text="🛒 Purchase Medicine", command=open_medical_store, font=("Arial", 16, "bold"), bg="#FFC107", fg="black", padx=20, pady=10)
purchase_button.pack(pady=10)

# ✅ Run the GUI
root.mainloop()
