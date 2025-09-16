import pandas as pd
from tkinter import *
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import tkinter as tk
import subprocess

# ✅ Sample data for Osteoarthritis (10 samples and 10 symptoms)
data = {
    'Joint Pain': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Stiffness': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Swelling in Joints': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Tenderness': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Loss of Flexibility': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Crackling Sound': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Bone Spurs': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Muscle Weakness': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Joint Deformity': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Increased Pain with Activity': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Disease': ['Osteoarthritis'] * 10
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
    'Joint Pain': 'जोड़ों का दर्द (चलते समय या आराम के दौरान)',
    'Stiffness': 'जकड़न (सुबह के समय या लंबे आराम के बाद)',
    'Swelling in Joints': 'जोड़ों में सूजन (सूजन या लालिमा)',
    'Tenderness': 'कोमलता (दबाने पर दर्द होना)',
    'Loss of Flexibility': 'लचीलापन की कमी (जोड़ों का ठीक से न मुड़ना)',
    'Crackling Sound': 'चरमराहट (जोड़ों से आवाज आना)',
    'Bone Spurs': 'हड्डी की गांठें (हड्डी में छोटे उभार बनना)',
    'Muscle Weakness': 'मांसपेशियों की कमजोरी (कमजोरी या थकान महसूस होना)',
    'Joint Deformity': 'जोड़ों का विकृत होना (असामान्य आकृति लेना)',
    'Increased Pain with Activity': 'गतिविधि के साथ दर्द बढ़ना (व्यायाम या चलने के बाद दर्द)'
}

# ✅ Disease info and medicines
disease_info = {
    "Osteoarthritis": {
        'info_en': "Osteoarthritis is a degenerative joint disease where the cartilage wears down over time, causing joint pain and stiffness.",
        'info_hi': "ऑस्टियोआर्थराइटिस एक अपक्षयी संयुक्त रोग है जिसमें उपास्थि धीरे-धीरे घिस जाती है, जिससे जोड़ में दर्द और जकड़न होती है।",
        'medicines': [
            "Pain relievers (Paracetamol, Ibuprofen) – Reduces pain and inflammation",
            "Corticosteroid injections – Reduces joint swelling and pain",
            "Hyaluronic acid injections – Improves joint lubrication",
            "Physical therapy – Strengthens muscles around the joint",
            "Joint replacement surgery – In severe cases"
        ]
    }
}

# ✅ Initialize predicted disease variable
predicted_disease = None

# ✅ GUI setup
root = Tk()
root.title("Osteoarthritis Prediction System")
root.geometry("700x700")
root.configure(bg="#f4f4f4")

# ✅ Title Label
title_label = Label(root, text="🦴 Osteoarthritis Prediction Using Symptoms", font=("Arial", 20, "bold"), bg="#f4f4f4", fg="#333")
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
