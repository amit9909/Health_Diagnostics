import pandas as pd
from tkinter import *
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import webbrowser
import tkinter as tk
import subprocess

# ✅ Sample data for Flu (10 samples and 10 symptoms)
data = {
    'Cough': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Fever': [0, 1, 1, 0, 0, 1, 1, 0, 0, 1],
    'Fatigue': [1, 0, 1, 0, 1, 0, 1, 0, 1, 1],
    'Dizziness': [0, 1, 0, 1, 0, 1, 0, 1, 0, 0],
    'Sneezing': [1, 0, 1, 0, 1, 0, 0, 1, 1, 0],
    'Sore Throat': [0, 1, 0, 1, 0, 1, 1, 0, 0, 1],
    'Runny Nose': [1, 0, 1, 0, 1, 0, 0, 1, 1, 0],
    'Muscle Pain': [0, 1, 0, 1, 0, 1, 1, 0, 0, 1],
    'Chest Congestion': [1, 0, 1, 0, 1, 0, 0, 1, 1, 0],
    'Weakness': [0, 1, 0, 1, 0, 1, 1, 0, 0, 1],
    'Disease': ['Flu'] * 10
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
    'Cough': 'खाँसी (खाँसी)',
    'Fever': 'बुखार (ताप)',
    'Fatigue': 'थकान (अलसाई)',
    'Dizziness': 'चक्कर आना (घूमना)',
    'Sneezing': 'छींक (छींकना)',
    'Sore Throat': 'गले में खराश (गला दुखना)',
    'Runny Nose': 'नाक बहना (नाक से पानी गिरना)',
    'Muscle Pain': 'मांसपेशियों में दर्द (दर्द)',
    'Chest Congestion': 'छाती जाम (छाती में बलगम)',
    'Weakness': 'कमजोरी (थकावट)'
}

# ✅ Disease info and medicines
disease_info = {
    'Flu': {
        'info_en': "Flu is a viral infection that attacks the respiratory system — your nose, throat and lungs.",
        'info_hi': "फ्लू एक वायरल संक्रमण है जो आपकी श्वसन प्रणाली पर हमला करता है — आपकी नाक, गला और फेफड़े।",
        'medicines': [
            "Paracetamol (पैरासिटामोल) - 500mg",
            "Ibuprofen (इबुप्रोफेन) - 400mg",
            "Cough Syrup (कफ सिरप) - 10ml"
        ]
    }
}

# ✅ Initialize predicted disease variable
predicted_disease = None

# ✅ GUI setup
root = Tk()
root.title("Flu Prediction System")
root.geometry("700x650")
root.configure(bg="#f4f4f4")

# ✅ Title Label
title_label = Label(root, text="⚕️ Flu Prediction Using Symptoms", font=("Arial", 20, "bold"), bg="#f4f4f4", fg="#333")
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

        # ✅ Show basic info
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

def med():
        try:
            subprocess.Popen(["python", "appointment.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

# ✅ Doctor Consultation Button
consult_button = Button(root, text="👨‍⚕️ Consult Doctor",font=("Arial", 16, "bold"), bg="#FF5722", fg="white", padx=20, pady=10,command=med)
consult_button.pack(pady=10)


# ✅ Purchase Medicine function
def purchase_medicine():
    if predicted_disease and predicted_disease in disease_info:
        medicines = "\n".join(disease_info[predicted_disease]['medicines'])
        confirm = messagebox.askyesno("Purchase Medicine", f"💊 Available Medicines for {predicted_disease}:\n\n{medicines}\n\nDo you want to proceed with the purchase?")
        if confirm:
            messagebox.showinfo("Purchase Successful", "✅ Your medicines have been ordered successfully!")
        else:
            messagebox.showinfo("Purchase Cancelled", "❌ Purchase cancelled.")
    else:
        messagebox.showwarning("Warning", "Please predict the disease first.")

def dawa():
        try:
            subprocess.Popen(["python", "store.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

# ✅ Purchase Medicine Button
purchase_button = Button(root, text="🛒 Purchase Medicine", command=dawa, font=("Arial", 16, "bold"), bg="#FFC107", fg="black", padx=20, pady=10)
purchase_button.pack(pady=10)

# ✅ Run the GUI
root.mainloop()
