from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from time import strftime
from datetime import datetime
import tkinter as tk
import subprocess


import subprocess
class Main:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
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
        frame.place(x=275, y=50, width=720, height=50)  

        register_lbl = Label(frame, text="Empowering Your Health - Your Wellness, Our Mission.", 
                             font=("times new roman", 20, "bold"), 
                             fg="#FFD700", bg="#00192d")
        register_lbl.place(x=30, y=5)
        

        # Time Label
        self.title_lbl = Label(self.root, bg="#00192d", fg="#E0F7FA", font=('times new roman', 14, 'bold'))
        self.title_lbl.place(x=1230, y=15, width=110, height=45)
        self.time()


           # ✅ Create buttons and exit icon
        self.create_buttons()
        self.create_exit_icon()  # 👉 Call the exit button creation here!

        # ✅ Create buttons
        self.create_buttons()

    # ✅ Time Function
    def time(self):
        string = strftime('%H:%M:%S %p')
        self.title_lbl.config(text=string)
        self.title_lbl.after(1000, self.time)

    # ✅ Create Buttons Function
    def create_buttons(self):
        button_data = [
            ("Patient Information", r"D:\Health_diagnostic\images\b1.jpg", self.open_patient_info, 200, 180),
            ("Symptom Diseases", r"D:\Health_diagnostic\images\detector.jpg", self.symptom, 450, 180),
            ("Other Diseases", r"D:\Health_diagnostic\images\testbased.jpg", self.based, 700, 180),
            ("Appointment", r"D:\Health_diagnostic\images\appointment.jpg", self.appoint, 950, 180),
            ("Reports & Analytics", r"D:\Health_diagnostic\images\reportss.jpg", self.report, 200, 430),
            ("Personal ChatBot", r"D:\Health_diagnostic\images\chatbot.jpg", self.chatbot, 450, 430),
            ("Medical Store", r"D:\Health_diagnostic\images\medical.jpg", self.store, 700, 430),
            ("Wellness Plan", r"D:\Health_diagnostic\images\food.jpg", self.iExit, 950, 430)
        ]

        self.button_images = {}  # Store references to avoid garbage collection

        for text, img_path, command, x, y in button_data:
            try:
                # Load and resize the image
                img = Image.open(img_path)
                img = img.resize((170, 145), Image.Resampling.LANCZOS)  # Resize to 120x120
                self.button_images[text] = ImageTk.PhotoImage(img)

                # Create button with image
                btn = Button(
                    self.root, 
                    text=text, 
                    image=self.button_images[text], 
                    compound=TOP, 
                    font=("Arial", 11, "bold"), 
                    bg="#f0f0f0", 
                    fg="#333333", 
                    bd=2, 
                    relief=RIDGE, 
                    activebackground="#d1d1d1", 
                    cursor="hand2", 
                    command=command
                )
                btn.place(x=x, y=y, width=150, height=180)  # Set consistent button size
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image '{img_path}': {e}")


    def open_patient_info(self):
        try:
            subprocess.Popen(["python", "info.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Patient Information window: {e}")
    

    # ✅ Create Exit Icon at Bottom
    def create_exit_icon(self):
        try:
            exit_img_path = r"D:\Health_diagnostic\images\exit.jpg"
            exit_img = Image.open(exit_img_path).resize((50, 50), Image.Resampling.LANCZOS)
            self.exit_icon = ImageTk.PhotoImage(exit_img)

            exit_btn = Button(
                self.root,
                image=self.exit_icon,
                bg="#f0f0f0",
                activebackground="#d1d1d1",
                bd=0,
                relief=FLAT,
                cursor="hand2",
                command=self.iExit
            )
            exit_btn.place(relx=0.47, rely=0.9, anchor=CENTER) 
             # Place at the bottom center
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load Exit icon: {e}")



    def symptom(self):
        try:
            subprocess.Popen(["python", "symptom.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    def store(self):
        try:
            subprocess.Popen(["python", "store.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    def appoint(self):
        try:
            subprocess.Popen(["python", "appointment.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")

    def report(self):
        try:
            subprocess.Popen(["python", "report.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")


    def based(self):
        try:
            subprocess.Popen(["python", "testbased.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Symptom window: {e}")


    def chatbot(self):
        try:
            subprocess.Popen(["python", "chatbot.py"])  # Opens info.py as a separate window
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open ChatBot window: {e}")

    # ✅ Open Image Folder
    def open_img(self):
        try:
            os.startfile("data")
        except FileNotFoundError:
            messagebox.showerror("Error", "Folder 'data' not found!")

    def iExit(self):
        try:
            subprocess.Popen(["python", "fitness.py"])  # Opens fitness.py as a separate window
            self.root.destroy()  # Closes the current window after opening fitness.py
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Fitness window: {e}")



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
    root = Tk()
    app = Main(root)
    root.mainloop()
