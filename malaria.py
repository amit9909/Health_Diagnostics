import pandas as pd
from tkinter import *
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import tkinter as tk
import subprocess

# ✅ Sample data for Malaria (10 samples and 10 symptoms)
data = {
    'Fever': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Chills': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Sweating': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Headache': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Muscle Pain': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Nausea': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Vomiting': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Fatigue': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Abdominal Pain': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Rapid Breathing': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Disease': ['Malaria'] * 10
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
    'Fever': 'बुखार (तेज़ बुखार)',
    'Chills': 'ठंड लगना (बिना वजह ठंड महसूस होना)',
    'Sweating': 'पसीना आना (अधिक पसीना आना)',
    'Headache': 'सिर दर्द (तेज़ सिर दर्द)',
    'Muscle Pain': 'मांसपेशियों में दर्द (शरीर में दर्द)',
    'Nausea': 'जी मिचलाना (उल्टी का मन करना)',
    'Vomiting': 'उल्टी (जी मिचलाने के बाद उल्टी)',
    'Fatigue': 'थकान (शरीर में कमजोरी)',
    'Abdominal Pain': 'पेट दर्द (पेट में मरोड़)',
    'Rapid Breathing': 'तेज़ सांस लेना (सांस फूलना)'
}

# ✅ Disease info and medicines
disease_info = {
    'Malaria': {
        'info_en': "Malaria is a mosquito-borne disease caused by parasites. It spreads through the bites of infected female Anopheles mosquitoes.",
        'info_hi': "मलेरिया एक मच्छर जनित बीमारी है जो परजीवियों के कारण होती है। यह संक्रमित मादा एनोफिलीज मच्छरों के काटने से फैलती है।",
        'medicines': [
            "Artemether and Lumefantrine (आर्टीमीथर और लुमेफैंट्रिन) - 80mg",
            "Quinine (क्विनीन) - 600mg",
            "Doxycycline (डॉक्सीसाइक्लिन) - 100mg",
            "Primaquine (प्राइमाक्विन) - 15mg"
        ]
    }
}

# ✅ Initialize predicted disease variable
predicted_disease = None

# ✅ GUI setup
root = Tk()
root.title("Malaria Prediction System")
root.geometry("700x700")
root.configure(bg="#f4f4f4")

# ✅ Title Label
title_label = Label(root, text="🦟 Malaria Prediction Using Symptoms", font=("Arial", 20, "bold"), bg="#f4f4f4", fg="#333")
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
