import os
import tkinter as tk
from tkinter import messagebox, Frame, Label, Text, Entry, Button, StringVar, OptionMenu, Radiobutton
from PIL import Image, ImageTk
import time

class HealthDiagnosticApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Health Diagnostic System")
        self.root.geometry("1550x800+0+0")

        # Load and resize background image
        bg_path = os.path.join(r"D:\Health_diagnostic\images\mainbg1.jpg")
        img = Image.open(bg_path).resize((1550, 800), Image.Resampling.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)

        # Background Label
        self.bg_img = Label(self.root, image=self.bg)
        self.bg_img.place(x=0, y=0, relwidth=1, relheight=1)

        # Title Frame
        frame = Frame(self.root)
        frame.place(x=350, y=20, width=600, height=80)  

        register_lbl = Label(frame, text="बीमारियों को जानें, स्वस्थ जीवन अपनाएं।", 
                             font=("times new roman", 20, "bold"), 
                             fg="red")
        register_lbl.place(x=70, y=20)

        # Time Label
        self.title_lbl = Label(self.root, bg="#00192d", fg="#E0F7FA", font=('times new roman', 14, 'bold'))
        self.title_lbl.place(x=1230, y=15, width=110, height=45)
        self.update_time()

        # ========== Patient Information Form ==========
        self.create_patient_form()

    def update_time(self):
        current_time = time.strftime('%H:%M:%S %p')
        self.title_lbl.config(text=current_time)
        self.root.after(1000, self.update_time)

    def create_patient_form(self):
        form_frame = Frame(self.root, bg="#E0F7FA")
        form_frame.place(x=110, y=120, width=1100, height=600)

        title = Label(form_frame, text="Patient  Information", font=("times new roman", 22, "bold"), fg="black")
        title.place(x=450, y=5)

        # ===== Basic Information =====
        Label(form_frame, text="Full Name:", font=("times new roman", 16), bg="#E0F7FA").place(x=50, y=70)
        self.entry_name = Entry(form_frame, font=("times new roman", 14), width=30)
        self.entry_name.place(x=250, y=70)

        Label(form_frame, text="Date of Birth (DD-MM-YY):", font=("times new roman", 12), bg="#E0F7FA").place(x=50, y=110)
        self.entry_dob = Entry(form_frame, font=("times new roman", 14), width=30)
        self.entry_dob.place(x=250, y=110)

        Label(form_frame, text="Gender:", font=("times new roman", 16), bg="#E0F7FA").place(x=50, y=150)
        self.gender_var = StringVar()
        Radiobutton(form_frame, text="Male", variable=self.gender_var, value="Male", bg="#E0F7FA").place(x=250, y=150)
        Radiobutton(form_frame, text="Female", variable=self.gender_var, value="Female", bg="#E0F7FA").place(x=320, y=150)

        # ===== Contact Information =====
        Label(form_frame, text="Contact:", font=("times new roman", 16), bg="#E0F7FA").place(x=50, y=190)
        self.entry_contact = Entry(form_frame, font=("times new roman", 14), width=30)
        self.entry_contact.place(x=250, y=190)

        Label(form_frame, text="Address:", font=("times new roman", 16), bg="#E0F7FA").place(x=50, y=230)
        self.entry_address = Text(form_frame, font=("times new roman", 14), width=30, height=2)
        self.entry_address.place(x=250, y=230)

        # ===== Medical History =====
        Label(form_frame, text="Medical History:", font=("times new roman", 16), bg="#E0F7FA").place(x=50, y=290)
        self.entry_medical_history = Text(form_frame, font=("times new roman", 14), width=30, height=2)
        self.entry_medical_history.place(x=250, y=290)

        Label(form_frame, text="Current Medications:", font=("times new roman", 16), bg="#E0F7FA").place(x=50, y=350)
        self.entry_medications = Text(form_frame, font=("times new roman", 14), width=30, height=2)
        self.entry_medications.place(x=250, y=350)

        # ===== Vitals =====
        Label(form_frame, text="Height (cm):", font=("times new roman", 16), bg="#E0F7FA").place(x=600, y=70)
        self.entry_height = Entry(form_frame, font=("times new roman", 14), width=10)
        self.entry_height.place(x=800, y=70)

        Label(form_frame, text="Weight (kg):", font=("times new roman", 16), bg="#E0F7FA").place(x=600, y=110)
        self.entry_weight = Entry(form_frame, font=("times new roman", 14), width=10)
        self.entry_weight.place(x=800, y=110)

        Label(form_frame, text="Blood Pressure (mmHg):", font=("times new roman", 14), bg="#E0F7FA").place(x=600, y=150)
        self.entry_bp = Entry(form_frame, font=("times new roman", 14), width=10)
        self.entry_bp.place(x=800, y=150)

        Label(form_frame, text="Heart Rate (bpm):", font=("times new roman", 16), bg="#E0F7FA").place(x=600, y=190)
        self.entry_hr = Entry(form_frame, font=("times new roman", 14), width=10)
        self.entry_hr.place(x=800, y=190)

        Label(form_frame, text="Blood Sugar (mg/dL):", font=("times new roman", 16), bg="#E0F7FA").place(x=600, y=230)
        self.entry_bs = Entry(form_frame, font=("times new roman", 14), width=10)
        self.entry_bs.place(x=800, y=230)

        # ===== Submit Button =====
        submit_btn = Button(form_frame, text="Submit", font=("times new roman", 16, "bold"), bg="#c3c4c6", fg="black",
                            command=self.submit_form)
        submit_btn.place(x=500, y=500, width=150)

    def submit_form(self):
        data = {
            "Name": self.entry_name.get(),
            "Date of Birth": self.entry_dob.get(),
            "Gender": self.gender_var.get(),
            "Contact": self.entry_contact.get(),
            "Address": self.entry_address.get("1.0", tk.END).strip(),
            "Medical History": self.entry_medical_history.get("1.0", tk.END).strip(),
            "Medications": self.entry_medications.get("1.0", tk.END).strip(),
            "Height": self.entry_height.get(),
            "Weight": self.entry_weight.get(),
            "Blood Pressure": self.entry_bp.get(),
            "Heart Rate": self.entry_hr.get(),
            "Blood Sugar": self.entry_bs.get()
        }

        messagebox.showinfo("Form Submitted", f"Patient Info:\n\n{data}")

# Create the window and run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = HealthDiagnosticApp(root)
    root.mainloop()
