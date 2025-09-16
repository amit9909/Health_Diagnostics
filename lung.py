import os
import sys
import numpy as np
import pandas as pd
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, Input
from tensorflow.keras.preprocessing import image
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from tkinter import filedialog, messagebox, Label, Button, Entry, Checkbutton, IntVar, Tk, Toplevel, Scrollbar, Listbox, StringVar

# Fix encoding issue and suppress TensorFlow warnings
sys.stdout.reconfigure(encoding='utf-8')
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

# ------------------------------
# Load Clinical Data and Train Model
# ------------------------------
data = pd.read_csv('lung_cancer.csv')

X = data[['Age', 'Gender', 'Smoking', 'Exposure']].copy()
X.loc[:, 'Gender'] = X['Gender'].map({'Male': 1, 'Female': 0})
y = data['Cancer']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

clinical_model = RandomForestClassifier(n_estimators=100, random_state=42)
clinical_model.fit(X_train, y_train)

# ------------------------------
# CNN Model for Image Prediction
# ------------------------------
cnn_model = Sequential([
    Input(shape=(128, 128, 3)),
    Conv2D(32, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Flatten(),
    Dense(128, activation='relu'),
    Dropout(0.5),
    Dense(1, activation='sigmoid')
])

cnn_model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# ------------------------------
# Load and Preprocess Image
# ------------------------------
def load_image(file_path):
    try:
        img = image.load_img(file_path, target_size=(128, 128))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0).astype('float32')
        return img_array
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load image.\n{str(e)}")
        return None

# ------------------------------
# Predict Clinical Data
# ------------------------------
def predict_clinical():
    try:
        age = int(age_entry.get())
        gender = gender_var.get()
        smoking = int(smoking_entry.get())
        exposure = int(exposure_entry.get())

        input_data = pd.DataFrame([[age, gender, smoking, exposure]], columns=['Age', 'Gender', 'Smoking', 'Exposure'])
        prediction = clinical_model.predict(input_data)[0]

        if prediction == 1:
            result_label.config(text="Clinical Prediction: Lung Cancer Detected", fg="red")
        else:
            result_label.config(text="Clinical Prediction: No Lung Cancer", fg="green")

        # 🚨 Smoking Warning + Symptom Match
        if smoking >= 3 and symptoms_matched.get() == 1:
            messagebox.showwarning(
                "Health Warning",
                "Smoking 3 or more cigarettes per day combined with symptoms increases the risk of lung cancer.\n"
                "Consider getting a chest X-ray and consulting with a doctor."
            )

    except Exception as e:
        messagebox.showerror("Error", f"Invalid Input!\n{str(e)}")

# ------------------------------
# Open Check Medicine Window
# ------------------------------
def open_check_medicine():
    medicines = [
        "Aspirin", "Ibuprofen", "Paracetamol", "Amoxicillin", "Ciprofloxacin",
        "Metformin", "Losartan", "Amlodipine", "Simvastatin", "Omeprazole",
        "Atorvastatin", "Levothyroxine", "Prednisone", "Gabapentin", "Metoprolol",
        "Furosemide", "Citalopram", "Sertraline", "Albuterol", "Lisinopril"
    ]
    
    new_window = Toplevel(root)
    new_window.title("Check Medicine")
    new_window.geometry("400x400")

    label = Label(new_window, text="Available Medicines", font=("Arial", 14))
    label.pack(pady=10)

    scrollbar = Scrollbar(new_window)
    scrollbar.pack(side="right", fill="y")

    listbox = Listbox(new_window, yscrollcommand=scrollbar.set, width=40, height=15)
    for med in medicines:
        listbox.insert("end", med)
    listbox.pack(padx=10, pady=5)
    
    scrollbar.config(command=listbox.yview)

# ------------------------------
# Open Consult Doctor Window
# ------------------------------
def open_consult_doctor():
    os.system('python appointment.py')

# ------------------------------
# Open Purchase Medicine Window
# ------------------------------
def open_purchase_medicine():
    os.system('python store.py')

# ------------------------------
# Clear Placeholder
# ------------------------------
def clear_placeholder(event, entry, placeholder):
    if entry.get() == placeholder:
        entry.delete(0, "end")
        entry.config(fg="black")

# ------------------------------
# GUI - Tkinter Window
# ------------------------------
root = Tk()
root.title("Lung Cancer Detection System")
root.geometry("800x600")
root.configure(bg="#f4f4f9")

# ✅ Initialize IntVar after creating the root window
symptoms_matched = IntVar()

# Title
heading = Label(root, text="Lung Cancer Detection System", font=("Arial", 24, "bold"), bg="#f4f4f9")
heading.pack(pady=20)

# Age Input
age_entry = Entry(root, font=("Arial", 14), width=30, fg="gray")
age_entry.insert(0, "Enter Age")
age_entry.bind("<FocusIn>", lambda event: clear_placeholder(event, age_entry, "Enter Age"))
age_entry.pack(pady=5)

# Gender Input
gender_var = IntVar()
Label(root, text="Gender:", font=("Arial", 14), bg="#f4f4f9").pack()
Checkbutton(root, text="Male", variable=gender_var, onvalue=1, offvalue=0).pack()
Checkbutton(root, text="Female", variable=gender_var, onvalue=0, offvalue=1).pack()

# Smoking Input
smoking_entry = Entry(root, font=("Arial", 14), width=30, fg="gray")
smoking_entry.insert(0, "Cigarettes per day")
smoking_entry.bind("<FocusIn>", lambda event: clear_placeholder(event, smoking_entry, "Cigarettes per day"))
smoking_entry.pack(pady=5)

# Exposure Input
exposure_entry = Entry(root, font=("Arial", 14), width=30, fg="gray")
exposure_entry.insert(0, "Exposure to asbestos, pollution, etc.")
exposure_entry.bind("<FocusIn>", lambda event: clear_placeholder(event, exposure_entry, "Exposure to asbestos, pollution, etc."))
exposure_entry.pack(pady=5)

# ✅ Symptoms Checkbox
Checkbutton(root, text="Do you have symptoms (e.g., cough, chest pain, shortness of breath)?", variable=symptoms_matched).pack()

# Prediction Buttons
Button(root, text="Predict Clinical Data", command=predict_clinical, bg="#4CAF50", fg="white", font=("Arial", 14), width=30).pack(pady=5)

# Result Label
result_label = Label(root, text="", font=("Arial", 14), bg="#f4f4f9")
result_label.pack(pady=10)

# Additional Buttons
Button(root, text="Check Medicine", command=open_check_medicine, bg="#FFC107", font=("Arial", 14), width=30).pack(pady=5)
Button(root, text="Consult Doctor", command=open_consult_doctor, bg="#FF5722", font=("Arial", 14), width=30).pack(pady=5)
Button(root, text="Purchase Medicine", command=open_purchase_medicine, bg="#9C27B0", font=("Arial", 14), width=30).pack(pady=5)

# Quit Button
Button(root, text="Quit", command=root.quit, bg="#F44336", font=("Arial", 14), width=30).pack(pady=10)

# ------------------------------
# Start GUI
# ------------------------------
root.mainloop()
