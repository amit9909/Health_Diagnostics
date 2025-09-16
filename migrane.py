import pandas as pd
from tkinter import *
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import webbrowser

# ✅ Sample data for Migraine (10 samples and 10 symptoms)
data = {
    'Headache': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Nausea': [0, 1, 0, 1, 0, 1, 0, 1, 1, 0],
    'Sensitivity to Light': [1, 0, 1, 0, 1, 0, 0, 1, 1, 0],
    'Neck Stiffness': [0, 1, 0, 1, 0, 1, 1, 0, 0, 1],
    'Vomiting': [1, 0, 1, 0, 1, 0, 0, 1, 1, 0],
    'Blurred Vision': [0, 1, 0, 1, 0, 1, 1, 0, 0, 1],
    'Dizziness': [0, 1, 0, 1, 0, 1, 0, 1, 0, 0],
    'Fatigue': [1, 0, 1, 0, 1, 0, 1, 0, 1, 1],
    'Eye Pain': [1, 0, 1, 0, 1, 0, 0, 1, 1, 0],
    'Throbbing Pain': [0, 1, 0, 1, 0, 1, 1, 0, 0, 1],
    'Disease': ['Migraine'] * 10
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
    'Headache': 'सरदर्द (माथा दुखना)',
    'Nausea': 'उल्टी जैसा मन (जी मिचलाना)',
    'Sensitivity to Light': 'प्रकाश के प्रति संवेदनशीलता (रोशनी में जलन)',
    'Neck Stiffness': 'गर्दन में अकड़न (गरदन टेढ़ी होना)',
    'Vomiting': 'उल्टी (कै)',
    'Blurred Vision': 'धुंधली दृष्टि (धुंधला देखना)',
    'Dizziness': 'चक्कर आना (घूमना)',
    'Fatigue': 'थकान (अलसाई)',
    'Eye Pain': 'आंख में दर्द (आंख में जलन)',
    'Throbbing Pain': 'धड़कने वाला दर्द (धमकता दर्द)'
}

# ✅ Disease info and medicines
disease_info = {
    'Migraine': {
        'info_en': "Migraine is a headache that can cause severe throbbing pain or a pulsing sensation.",
        'info_hi': "माइग्रेन एक सिरदर्द है जो गंभीर धड़कते हुए दर्द या नाड़ी-संवेदन को जन्म दे सकता है।",
        'medicines': [
            "Ibuprofen (इबुप्रोफेन) - 400mg",
            "Paracetamol (पैरासिटामोल) - 500mg",
            "Sumatriptan (सुमाट्रिप्टान) - 50mg",
            "Naproxen (नेप्रोक्सेन) - 500mg"
        ]
    }
}

# ✅ Initialize predicted disease variable
predicted_disease = None

# ✅ GUI setup
root = Tk()
root.title("Migraine Prediction System")
root.geometry("700x650")
root.configure(bg="#f4f4f4")

# ✅ Title Label
title_label = Label(root, text="⚕️ Migraine Prediction Using Symptoms", font=("Arial", 20, "bold"), bg="#f4f4f4", fg="#333")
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
consult_button = Button(root, text="👨‍⚕️ Consult Doctor", font=("Arial", 16, "bold"), bg="#FF5722", fg="white", padx=20, pady=10)
consult_button.pack(pady=10)

# ✅ Run the GUI
root.mainloop()
