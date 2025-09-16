import pandas as pd
from tkinter import *
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import tkinter as tk
import subprocess

# ✅ Sample data for Chicken Pox (10 samples and 10 symptoms)
data = {
    'Fever': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Itchy Rash': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Red Spots on Skin': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Blisters': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Fatigue': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Loss of Appetite': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Sore Throat': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Headache': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Body Ache': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Swollen Lymph Nodes': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Disease': ['Chicken Pox'] * 10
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
    'Fever': 'बुखार (तेज़ी से बढ़ता तापमान)',
    'Itchy Rash': 'खुजली वाला दाना (शरीर पर लाल चकत्ते)',
    'Red Spots on Skin': 'त्वचा पर लाल धब्बे (दाग और निशान)',
    'Blisters': 'छाले (पानी भरे फफोले)',
    'Fatigue': 'थकान (कमज़ोरी महसूस होना)',
    'Loss of Appetite': 'भूख न लगना (खाने की इच्छा न होना)',
    'Sore Throat': 'गले में खराश (गला बैठना)',
    'Headache': 'सिर दर्द (भारीपन और दर्द)',
    'Body Ache': 'शरीर दर्द (मांसपेशियों में खिंचाव)',
    'Swollen Lymph Nodes': 'सूजी हुई लिम्फ ग्रंथियां (गर्दन और बगल में सूजन)'
}

# ✅ Disease info and medicines
disease_info = {
    'Chicken Pox': {
        'info_en': "Chicken Pox is a highly contagious disease caused by the varicella-zoster virus. It causes red, itchy spots and blisters all over the body.",
        'info_hi': "चिकन पॉक्स एक संक्रामक रोग है जो वैरिकेला जोस्टर वायरस के कारण होता है। यह शरीर पर लाल, खुजली वाले दाने और फफोले उत्पन्न करता है।",
        'medicines': [
            "Calamine Lotion (केलामाइन लोशन) - Apply on affected areas",
            "Paracetamol (पेरासिटामोल) - 500mg (For fever)",
            "Acyclovir (एसाइक्लोविर) - 400mg (Antiviral)",
            "Antihistamines (एंटीहिस्टामिन) - For itching relief"
        ]
    }
}

# ✅ Initialize predicted disease variable
predicted_disease = None

# ✅ GUI setup
root = Tk()
root.title("Chicken Pox Prediction System")
root.geometry("700x700")
root.configure(bg="#f4f4f4")

# ✅ Title Label
title_label = Label(root, text="🐔 Chicken Pox Prediction Using Symptoms", font=("Arial", 20, "bold"), bg="#f4f4f4", fg="#333")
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
