import tkinter as tk
from tkinter import messagebox
import subprocess
import os

# Function to open login.py
def on_login():
    if os.path.exists("login.py"):
        try:
            root.destroy()
            subprocess.Popen(["python", "login.py"])
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open login.py: {e}")
    else:
        messagebox.showerror("Error", "Login file not found!\nलॉगिन फ़ाइल नहीं मिली!")

# Function to open dashboard.py for Guest option
def on_guest():
    if os.path.exists("dashboard.py"):
        confirm = messagebox.askyesno("Guest Mode", "Are you sure you want to continue as Guest?\nक्या आप निश्चित रूप से अतिथि के रूप में जारी रखना चाहते हैं?")
        if confirm:
            try:
                root.destroy()
                subprocess.Popen(["python", "dashboard.py"])
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open dashboard.py: {e}")
    else:
        messagebox.showerror("Error", "Dashboard file not found!\nडैशबोर्ड फ़ाइल नहीं मिली!")

# Create main window
root = tk.Tk()
root.title("AI Health Diagnostic System | एआई स्वास्थ्य डायग्नोस्टिक सिस्टम")
root.state('zoomed')
root.configure(bg="#e8f6ff")

# Header Section
header = tk.Label(root, text="Health Diagnostic System | स्वास्थ्य निदान प्रणाली", font=("Montserrat", 26, "bold"), bg="#e8f6ff", fg="#0b5394")
header.pack(pady=(140, 5))

tagline = tk.Label(root, text="Your Personal AI Health Advisor | आपका व्यक्तिगत एआई स्वास्थ्य सलाहकार", font=("Montserrat", 16), bg="#e8f6ff", fg="#1c4b82")
tagline.pack(pady=(0, 20))

# Features Section
features_frame = tk.Frame(root, bg="#e8f6ff")
features_frame.pack(pady=(5, 20))

features = [
    "✔️ Fast and Accurate Diagnosis | तेज़ और सटीक निदान",
    "✔️ Doctor Consultation | डॉक्टर से परामर्श",
    "✔️ Buy Medicines Online | ऑनलाइन दवाइयाँ खरीदें",
    "✔️ Personalized Diet and Fitness Plans | व्यक्तिगत आहार और फिटनेस योजना",
    "✔️ Track Your Health Reports | अपने स्वास्थ्य रिपोर्ट्स को ट्रैक करें",
    "✔️ And Many More Functions | और भी कई सुविधाएँ"
]

for feature in features:
    feature_label = tk.Label(
        features_frame,
        text=feature,
        font=("Montserrat", 14),
        bg="#e8f6ff",
        fg="#333333",
        anchor="w"
    )
    feature_label.pack(anchor="w", padx=60, pady=3)


# Button Section (Centered)
button_frame = tk.Frame(root, bg="#e8f6ff")
button_frame.pack(pady=(10, 30))

btn_login = tk.Button(
    button_frame,
    text="LOGIN | लॉगिन",
    font=("Montserrat", 14, "bold"),
    bg="#0b5394",
    fg="white",
    width=16,
    height=1,
    command=on_login,
    relief="flat",
    cursor="hand2"
)
btn_login.grid(row=0, column=0, padx=15)

btn_guest = tk.Button(
    button_frame,
    text="GUEST | अतिथि",
    font=("Montserrat", 14, "bold"),
    bg="#4d79ff",
    fg="white",
    width=16,
    height=1,
    command=on_guest,
    relief="flat",
    cursor="hand2"
)
btn_guest.grid(row=0, column=1, padx=15)

# Testimonial Section
testimonial = tk.Label(root, text='"Take control of your health with quick and accurate insights! | त्वरित और सटीक जानकारी के साथ अपने स्वास्थ्य पर नियंत्रण रखें!"', font=("Montserrat", 12, "italic"), bg="#e8f6ff", fg="#1c4b82")
testimonial.pack(pady=(10, 20))

# Footer Section
footer = tk.Label(root, text="Powered by Amit's Group | © 2025 | Contact: kairati0553@gmail.com | संपर्क करें: kairati0553@gmail.com", font=("Montserrat", 10), bg="#e8f6ff", fg="#888888")
footer.pack(side="bottom", pady=10)

# Run the main loop
root.mainloop()
