import pandas as pd
from tkinter import *
from tkinter import messagebox
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import tkinter as tk
import subprocess

# ✅ Sample data for Alzheimer's Disease (10 samples and 10 symptoms)
data = {
    'Memory Loss': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Difficulty Planning': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Confusion with Time/Place': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Trouble Understanding Visual Images': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Difficulty Completing Tasks': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Changes in Mood/Personality': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Poor Judgment': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Withdrawal from Work/Social Activities': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Language Problems': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
    'Misplacing Things': [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    'Disease': ['Alzheimer\'s Disease'] * 10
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
    'Memory Loss': 'स्मृति हानि (याददाश्त कमजोर होना)',
    'Difficulty Planning': 'योजना बनाने में कठिनाई (समझने और योजना बनाने में दिक्कत)',
    'Confusion with Time/Place': 'समय और स्थान की गड़बड़ी (समय और जगह को लेकर भ्रम)',
    'Trouble Understanding Visual Images': 'दृश्य समझने में कठिनाई (दृश्यों को पहचानने में दिक्कत)',
    'Difficulty Completing Tasks': 'काम पूरा करने में कठिनाई (काम अधूरा रहना)',
    'Changes in Mood/Personality': 'मिजाज/व्यक्तित्व में बदलाव (स्वभाव में अचानक बदलाव)',
    'Poor Judgment': 'खराब निर्णय (गलत निर्णय लेना)',
    'Withdrawal from Work/Social Activities': 'सामाजिक गतिविधियों से दूरी (काम से या लोगों से दूर रहना)',
    'Language Problems': 'भाषा संबंधी समस्या (बोलने या समझने में कठिनाई)',
    'Misplacing Things': 'चीजें इधर-उधर रखना (चीजों को गलत जगह रखना)'
}

# ✅ Disease info and medicines
disease_info = {
    "Alzheimer's Disease": {
        'info_en': "Alzheimer's disease is a progressive brain disorder that causes memory loss and cognitive decline, affecting a person's ability to carry out daily tasks.",
        'info_hi': "अल्जाइमर एक मस्तिष्क संबंधी विकार है जिसमें स्मृति हानि और सोचने की क्षमता में गिरावट होती है, जिससे रोजमर्रा के कामों में कठिनाई होती है।",
        'medicines': [
            "Donepezil (Aricept) - Improves cognition",
            "Memantine (Namenda) - Helps with memory and learning",
            "Rivastigmine (Exelon) - Enhances brain communication",
            "Galantamine (Razadyne) - Improves brain function",
            "Antidepressants - Helps with mood changes"
        ]
    }
}

# ✅ Initialize predicted disease variable
predicted_disease = None

# ✅ GUI setup
root = Tk()
root.title("Alzheimer's Prediction System")
root.geometry("700x700")
root.configure(bg="#f4f4f4")

# ✅ Title Label
title_label = Label(root, text="🧠 Alzheimer's Prediction Using Symptoms", font=("Arial", 20, "bold"), bg="#f4f4f4", fg="#333")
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
