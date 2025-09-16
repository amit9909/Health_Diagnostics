import tkinter as tk
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import subprocess
from time import strftime

class Symp:
    def __init__(self, root):
        self.root = root
        self.root.title("स्वास्थ्य निदान प्रणाली (Health Diagnostic System)")
        self.root.geometry("1550x800+0+0")

        # ✅ Background Image
        bg_path = os.path.join(r"D:\Health_diagnostic\images\mainbg1.jpg")
        img = Image.open(bg_path).resize((1550, 800), Image.Resampling.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)

        self.bg_img = Label(self.root, image=self.bg)
        self.bg_img.place(x=0, y=0, relwidth=1, relheight=1)

        # ✅ Title Frame
        frame = Frame(self.root, bg="#00192d")
        frame.place(x=270, y=50, width=840, height=50)

        register_lbl = Label(frame, text="Healthy Body, Happy Life – Your Health, Our Responsibility ❤️", 
                             font=("times new roman", 20, "bold"), 
                             fg="#FFD700", bg="#00192d")
        register_lbl.place(x=30, y=5)

        # ✅ Time Display
        self.title_lbl = Label(self.root, bg="#00192d", fg="#E0F7FA", font=('times new roman', 14, 'bold'))
        self.title_lbl.place(x=1230, y=15, width=110, height=45)
        self.time()

        # ✅ Disease Category Frame
        self.category_frame = Frame(self.root, bg="#00192d", bd=2, relief=RIDGE)
        self.category_frame.place(x=270, y=150, width=840, height=500)

        # ✅ Title for Category Frame (Use grid)
        title = Label(self.category_frame, text="बीमारियों की श्रेणियाँ (Disease Categories)", 
                      font=("times new roman", 18, "bold"), fg="#FFD700", bg="#00192d")
        title.grid(row=0, column=0, columnspan=3, pady=20)

        # ✅ Create Disease Buttons
        self.create_disease_buttons()

    # ✅ Time Function
    def time(self):
        string = strftime('%H:%M:%S %p')
        self.title_lbl.config(text=string)
        self.title_lbl.after(1000, self.time)

    # ✅ Function to Show Subcategories
    def show_subcategories(self, disease, subcategories):
        sub_win = Toplevel(self.root)
        sub_win.title(f"{disease} Subcategories")
        sub_win.geometry("400x400")
        sub_win.configure(bg="#00192d")

        # Title for Subcategories Window
        title = Label(sub_win, text=f"{disease} के प्रकार", font=("times new roman", 18, "bold"), 
                      fg="#FFD700", bg="#00192d")
        title.pack(side=TOP, pady=10)

        for sub in subcategories:
            if sub == "Lung Cancer":
                # ✅ Open lung.py when Lung Cancer button is clicked
                btn = Button(sub_win, text=sub, width=30, height=2, 
                             font=("times new roman", 14), 
                             bg="#FFD700", fg="#00192d", 
                             activebackground="#FFD700", activeforeground="#00192d",
                             command=self.open_lung_cancer)
            else:
                # ✅ Other subcategories
                btn = Button(sub_win, text=sub, width=30, height=2, 
                             font=("times new roman", 14), 
                             bg="#FFD700", fg="#00192d", 
                             activebackground="#FFD700", activeforeground="#00192d",
                             command=lambda s=sub: self.select_subcategory(s))
            btn.pack(pady=5)

    # ✅ Function to Open lung.py
    def open_lung_cancer(self):
        try:
            subprocess.Popen(["python", "D:\\Health_diagnostic\\lung.py"])  # Adjust path if needed
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Lung Cancer module:\n{e}")

    # ✅ Function to Handle Subcategory Selection
    def select_subcategory(self, subcategory):
        messagebox.showinfo("Selection", f"You selected: {subcategory}")

    # ✅ Create Disease Buttons
    def create_disease_buttons(self):
        diseases = {
            "Cancer": ["Breast Cancer", "Lung Cancer", "Skin Cancer", "Prostate Cancer", "Blood Cancer"],
            "Heart Disease": ["Coronary Artery Disease", "Arrhythmia", "Heart Failure", "Congenital Heart Disease"],
            "Liver Disease": ["Hepatitis", "Liver Cirrhosis", "Liver Cancer"],
            "Kidney Disease": ["Chronic Kidney Disease", "Kidney Stones", "Polycystic Kidney Disease"],
            "Eye Disease": ["Cataract", "Glaucoma", "Macular Degeneration", "Conjunctivitis"],
            "Bone Disease": ["Osteoporosis", "Arthritis", "Fracture", "Bone Cancer"],
            "Skin Disease": ["Eczema", "Psoriasis", "Melanoma", "Vitiligo"],
            "Hair Problems": ["Hairfall", "Dandruff", "Alopecia"],
            "Blood Cancer": ["Leukemia", "Lymphoma", "Myeloma"]
        }

        row, col = 1, 0
        for disease, subcategories in diseases.items():
            # Create a button for each disease
            btn = Button(self.category_frame, text=disease, width=20, height=2, 
                         font=("times new roman", 14, "bold"), 
                         bg="#FFD700", fg="black", 
                         activebackground="#FFD700", activeforeground="#00192d",
                         command=lambda d=disease, s=subcategories: self.show_subcategories(d, s))
            btn.grid(row=row, column=col, padx=20, pady=15)

            col += 1
            if col > 2:  # Keep 3 buttons per row
                col = 0
                row += 1

# ✅ Main Loop
if __name__ == "__main__":
    root = Tk()
    app = Symp(root)
    root.mainloop()
