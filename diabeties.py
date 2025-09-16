import tkinter as tk
from tkinter import messagebox
import numpy as np
import joblib
import pandas as pd
import subprocess
from tkinter import messagebox, Button

# Load the trained model
model = joblib.load('diabetes_model.pkl')

def predict():
    try:
        input_data = [
            float(entry_pregnancies.get()), float(entry_glucose.get()), float(entry_blood_pressure.get()),
            float(entry_skin_thickness.get()), float(entry_insulin.get()), float(entry_bmi.get()),
            float(entry_dpf.get()), float(entry_age.get())
        ]
        input_df = pd.DataFrame([input_data], columns=[
            'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 
            'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'
        ])

        prediction = model.predict(input_df)[0]

        if prediction == 1:
            result = "You may have diabetes. Please consult a doctor."
            hindi_result = "आपको डायबिटीज हो सकती है। कृपया डॉक्टर से सलाह लें।"
            messagebox.showinfo("Result", f"{result}\n\n{hindi_result}")
            medicine_button.config(state="normal")
            doctor_button.config(state="normal")
            for btn in consultation_buttons:
                btn.config(state="normal")
        else:
            result = "You are healthy!"
            hindi_result = "आप स्वस्थ हैं!"
            messagebox.showinfo("Result", f"{result}\n\n{hindi_result}")
            medicine_button.config
            doctor_button.config
            for btn in consultation_buttons:
                btn.config
    except Exception as e:
        messagebox.showerror("Error", f"Invalid input: {e}")

def show_medicine_info():
    messagebox.showinfo("Medicine Info", "Suggested Medicines:\n\n1. Metformin\n2. Glipizide\n3. Insulin")

def show_doctor_info():
    messagebox.showinfo("Doctor Info", "Suggested Doctors:\n\n1. Endocrinologist\n2. Diabetologist\n3. Nutritionist")

# Create the main window
root = tk.Tk()
root.title("Diabetes Prediction System")
root.geometry("600x600")
root.configure(bg="#f9f9f9")

# Center window on the screen
root.eval('tk::PlaceWindow . center')

# Title
title_label = tk.Label(root, text="🔍 Diabetes Prediction", font=("Arial", 20, "bold"), bg="#f9f9f9", fg="#212121")
title_label.grid(row=0, column=0, columnspan=2, pady=15, sticky="ew")

# Placeholder functions
def clear_placeholder(event, entry, placeholder):
    if entry.get() == placeholder:
        entry.delete(0, tk.END)
        entry.config(fg="#000")

def add_placeholder(entry, placeholder):
    if entry.get() == "":
        entry.insert(0, placeholder)
        entry.config(fg="#aaa")

# Form Inputs with Placeholder Text
labels = [
    ("Pregnancies:", "0"),
    ("Glucose:", "120"),
    ("Blood Pressure:", "70"),
    ("Skin Thickness:", "20"),
    ("Insulin:", "85"),
    ("BMI:", "24.5"),
    ("DPF:", "0.5"),
    ("Age:", "25")
]

entries = []
for i, (label, placeholder) in enumerate(labels):
    tk.Label(root, text=label, font=("Arial", 14), bg="#f9f9f9").grid(row=i + 1, column=0, pady=5, sticky="e", padx=5)
    entry = tk.Entry(root, font=("Arial", 14), width=20, bg="#f4f4f4", relief="solid", borderwidth=1, fg="#aaa")
    entry.insert(0, placeholder)
    entry.bind("<FocusIn>", lambda event, e=entry, p=placeholder: clear_placeholder(event, e, p))
    entry.bind("<FocusOut>", lambda event, e=entry, p=placeholder: add_placeholder(e, p))
    entry.grid(row=i + 1, column=1, pady=5, padx=10,sticky="w")
    entries.append(entry)

# Unpack entries
entry_pregnancies, entry_glucose, entry_blood_pressure, entry_skin_thickness, entry_insulin, entry_bmi, entry_dpf, entry_age = entries

# Predict Button
predict_button = tk.Button(root, text="🔍 Predict", font=("Arial", 14, "bold"), bg="#4CAF50", fg="white", 
                           padx=10, pady=5, command=predict)
predict_button.grid(row=9, column=0, columnspan=2, pady=10, sticky="s", padx=20)

# Medicine Info Button
medicine_button = tk.Button(root, text="💊 Check Medicines", font=("Arial", 14, "bold"), bg="#2196F3", fg="white", 
                            padx=10, pady=5, command=show_medicine_info)
medicine_button.grid(row=10, column=0, columnspan=2, pady=10, sticky="s", padx=20)

# Doctor Info Button
doctor_button = tk.Button(root, text="👨‍⚕️ Doctor Info", font=("Arial", 14, "bold"), bg="#FF5722", fg="white", 
                          padx=10, pady=5, command=show_doctor_info)
doctor_button.grid(row=11, column=0, columnspan=2, pady=10, sticky="s", padx=20)

# Consultation Frame
consultation_frame = tk.Frame(root, bg="#f4f4f4")
consultation_frame.grid(row=12, column=0, columnspan=2, pady=10)

# Consultation Buttons
consultation_buttons = [
    tk.Button(consultation_frame, text="👨‍⚕️ Endocrinologist", bg="#FFC107", fg="#000", padx=20, pady=10),
    tk.Button(consultation_frame, text="👨‍⚕️ Diabetologist", bg="#FFC107", fg="#000", padx=20, pady=10),
    tk.Button(consultation_frame, text="🍎 Nutritionist", bg="#FFC107", fg="#000", padx=20, pady=10)
]

# Pack consultation buttons
for btn in consultation_buttons:
    btn.pack(side="left", padx=10)

# Configure columns for equal width
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)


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

def dawai():
        try:
            subprocess.Popen(["python", "store.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

# ✅ Purchase Medicine Button
purchase_button = Button(root, text="🛒 Purchase Medicine", command=dawai, font=("Arial", 16, "bold"), bg="#FFC107", fg="black", padx=20, pady=10)
purchase_button.grid(row=13, column=0, columnspan=2, pady=10)  # Adjust row and column as needed



# Run the App
root.mainloop()
