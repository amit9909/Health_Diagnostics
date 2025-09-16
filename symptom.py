import tkinter as tk
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from time import strftime
import subprocess


class Symp:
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
        frame = Frame(self.root, bg="#00192d")
        frame.place(x=70, y=50, width=1150, height=50)

        register_lbl = Label(frame, text="Your body speaks through every symptom — understand it, and you'll find the path to healing.", 
                             font=("times new roman", 20, "bold"), 
                             fg="#FFD700", bg="#00192d")
        register_lbl.place(x=30, y=5)

        # Time Label
        self.title_lbl = Label(self.root, bg="grey", fg="black", font=('times new roman', 14, 'bold'))
        self.title_lbl.place(x=1230, y=15, width=110, height=45)
        self.time()

        # ✅ Create buttons
        self.create_buttons()

    # ✅ Time Function
    def time(self):
        string = strftime('%H:%M:%S %p')
        self.title_lbl.config(text=string)
        self.title_lbl.after(1000, self.time)

    def more_symptom(self):
        try:
            subprocess.Popen(["python", "more_symp.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    # ✅ Create Buttons Function
    def create_buttons(self):
        button_data = [
            ("Diabetes", "मधुमेह (शुगर की बीमारी)", r"D:\Health_diagnostic\images\diabetes.jpg", self.diab, 200, 180),
            ("Heart Disease", "हृदय रोग (दिल की बीमारी)", r"D:\Health_diagnostic\images\heart.jpg", self.heart, 450, 180),
            ("Influenza (Flu)", "फ्लू (जुकाम और बुखार)", r"D:\Health_diagnostic\images\flu.jpg", self.flu, 700, 180),
            ("Asthma", "दमा (सांस की बीमारी)", r"D:\Health_diagnostic\images\asthma.jpg", self.asthma, 950, 180),
            ("Migraine", "अधकपारी (सिर का तेज़ दर्द)", r"D:\Health_diagnostic\images\migrane.jpg", self.migrane, 200, 430),
            ("Pneumonia", "निमोनिया (फेफड़ों का संक्रमण)", r"D:\Health_diagnostic\images\pneumonia.jpg", self.pneumonia, 450, 430),
            ("Arthritis", "गठिया (जोड़ों का दर्द)", r"D:\Health_diagnostic\images\arthritis.jpg", self.arthritis, 700, 430),
            ("Anemia", "खून की कमी", r"D:\Health_diagnostic\images\Anemia.jpg", self.anemia, 950, 430)
        ]

        self.button_images = {}

        for english, hindi, img_path, command, x, y in button_data:
            try:
                # Load and resize the image
                img = Image.open(img_path).resize((200, 140), Image.Resampling.LANCZOS)
                self.button_images[english] = ImageTk.PhotoImage(img)

                # Create button with image and text
                btn = Button(
                    self.root,
                    image=self.button_images[english],
                    compound=TOP,
                    font=("Arial", 12, "bold"),
                    bg="#f0f0f0",
                    fg="#333333",
                    bd=2,
                    relief=RIDGE,
                    activebackground="#d1d1d1",
                    cursor="hand2",
                    command=command
                )
                btn.place(x=x, y=y, width=170, height=210)

                # Add separate labels for English and Hindi
                Label(self.root, text=english, font=("Arial", 12, "bold"), bg="#f0f0f0").place(x=x, y=y + 150, width=170)
                Label(self.root, text=hindi, font=("Arial", 10), bg="#f0f0f0").place(x=x, y=y + 170, width=170)

            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image '{img_path}': {e}")

        # ✅ Add 'More' Button
        more_btn = Button(self.root, text="More", font=("Arial", 16, "bold"), bg="#FFD700", fg="#00192d", 
                          bd=3, relief=RAISED, activebackground="#FFC107", cursor="hand2", 
                          command=self.more_symptom)
        more_btn.place(x=550, y=670, width=200, height=50)

    # ✅ More Options Window
    def more_options(self):
        messagebox.showinfo("More Options", "More symptom diseases will be added soon!")

    # ✅ Open Image Folder
    def open_img(self):
        try:
            os.startfile("data")
        except FileNotFoundError:
            messagebox.showerror("Error", "Folder 'data' not found!")

    # ✅ Exit Application
    def iExit(self):
        result = messagebox.askyesno("Face Recognition", "Are you sure you want to exit?")
        if result:
            self.root.destroy()


    def diab(self):
        try:
            subprocess.Popen(["python", "diabeties.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    def heart(self):
        try:
            subprocess.Popen(["python", "heart.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    def asthma(self):
        try:
            subprocess.Popen(["python", "asthma.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")


    def migrane(self):
        try:
            subprocess.Popen(["python", "migrane.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    def flu(self):
        try:
            subprocess.Popen(["python", "flu.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")
    def pneumonia(self):
        try:
            subprocess.Popen(["python", "pneumonia.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    def arthritis(self):
        try:
            subprocess.Popen(["python", "arthritis.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    def anemia(self):
        try:
            subprocess.Popen(["python", "anemia.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    # ✅ Sample Placeholder Windows
    def student_details(self):
        messagebox.showinfo("Patient Information", "Patient Information Window")

    def face_data(self):
        messagebox.showinfo("Symptom Checker", "Symptom Checker Window")

    def attendance(self):
        messagebox.showinfo("Reports & Analytics", "Reports & Analytics Window")

    def train_data(self):
        messagebox.showinfo("Data Training Module", "Data Training Module Window")

    def developer_data(self):
        messagebox.showinfo("Inventory Management", "Inventory Management Window")

    def help_data(self):
        messagebox.showinfo("Appointment", "Appointment Window")

# ✅ Start the Application
if __name__ == "__main__":
    root = tk.Tk()
    app = Symp(root)
    root.mainloop()
