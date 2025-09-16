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
        self.root.title("स्वास्थ्य निदान प्रणाली (Health Diagnostic System)")
        self.root.geometry("1550x800+0+0")

        # ✅ Background Image
        bg_path = os.path.join(r"D:\Health_diagnostic\images\mainbg1.jpg")
        img = Image.open(bg_path).resize((1550, 800), Image.Resampling.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.bg).place(x=0, y=0, relwidth=1, relheight=1)

        # ✅ Title Frame
        frame = Frame(self.root, bg="#00192d")
        frame.place(x=275, y=50, width=720, height=50)
        Label(frame, text="आपके स्वास्थ्य की शक्ति - आपकी भलाई, हमारा मिशन", 
              font=("times new roman", 20, "bold"), fg="#FFD700", bg="#00192d").place(x=30, y=5)

        # ✅ Time Display
        self.title_lbl = Label(self.root, bg="#00192d", fg="#E0F7FA", font=('times new roman', 14, 'bold'))
        self.title_lbl.place(x=1230, y=15, width=110, height=45)
        self.update_time()

        # ✅ Create Disease Buttons
        self.create_disease_buttons()

    # ✅ Time Function
    def update_time(self):
        self.title_lbl.config(text=strftime('%H:%M:%S %p'))
        self.title_lbl.after(1000, self.update_time)

    # ✅ Function to Show Details in New Window
    def show_details(self, disease):
        disease_info = {
            "क्षय रोग (Tuberculosis)": "लक्षण: लगातार खांसी, वजन घटना, बुखार, रात को पसीना।",
            "मलेरिया (Malaria)": "लक्षण: बुखार, ठंड लगना, पसीना आना, सिर दर्द।",
            "डेंगू बुखार (Dengue Fever)": "लक्षण: उच्च बुखार, सिर दर्द, जोड़ों और मांसपेशियों में दर्द।",
            "चेचक (Chickenpox)": "लक्षण: खुजली वाला दाने, बुखार, थकान।",
            "खसरा (Measles)": "लक्षण: उच्च बुखार, दाने, खांसी, नाक बहना।",
            "एचआईवी/एड्स (HIV/AIDS)": "लक्षण: वजन घटना, थकान, बुखार, सूजी हुई लिम्फ नोड्स।",
            "सीओपीडी (COPD)": "लक्षण: सांस फूलना, लगातार खांसी, थकान।",
            "ब्रोंकाइटिस (Bronchitis)": "लक्षण: बलगम वाली खांसी, सीने में बेचैनी, सांस फूलना।",
            "मिर्गी (Epilepsy)": "लक्षण: दौरे, भ्रम, होश खोना।",
            "अल्जाइमर रोग (Alzheimer's Disease)": "लक्षण: याददाश्त खोना, भ्रम, संवाद में कठिनाई।",
            "पार्किंसन रोग (Parkinson's Disease)": "लक्षण: कांपना, मांसपेशियों में कठोरता, धीमी गति।",
            "मल्टीपल स्क्लेरोसिस (Multiple Sclerosis)": "लक्षण: सुन्नता, मांसपेशियों की कमजोरी, दृष्टि हानि।",
            "जीईआरडी (GERD)": "लक्षण: सीने में जलन, दर्द, भोजन का वापस आना।",
            "पेप्टिक अल्सर (Peptic Ulcer)": "लक्षण: पेट में जलन, मतली, सूजन।",
            "क्रोहन रोग (Crohn's Disease)": "लक्षण: पेट दर्द, दस्त, थकान।",
            "अल्सरेटिव कोलाइटिस (Ulcerative Colitis)": "लक्षण: मलाशय से रक्तस्राव, दस्त, पेट दर्द।",
            "हाइपोथायरायडिज्म (Hypothyroidism)": "लक्षण: थकान, वजन बढ़ना, ठंड लगना।",
            "टाइफॉइड (Typhoid)": "लक्षण: तेज बुखार, पेट दर्द, सिरदर्द, भूख न लगना, दस्त।",
            "ऑस्टियोआर्थराइटिस (Osteoarthritis)": "लक्षण: जोड़ो में दर्द, कठोरता, सूजन।",
            "फाइब्रोमायल्जिया (Fibromyalgia)": "लक्षण: व्यापक मांसपेशियों में दर्द, थकान, नींद की समस्या।"
        }

        info = disease_info.get(disease, "कोई जानकारी उपलब्ध नहीं है।")

        details_window = Toplevel(self.root)
        details_window.title(f"{disease} की जानकारी")
        details_window.geometry("500x300")
        details_window.configure(bg="#00192d")

        Label(details_window, text=disease, font=("times new roman", 20, "bold"), bg="#00192d", fg="#FFD700").pack(pady=10)
        Label(details_window, text=info, font=("times new roman", 14), bg="#00192d", fg="#E0F7FA", wraplength=450, justify="left").pack(pady=5)

        if disease == "क्षय रोग (Tuberculosis)":
            Button(details_window, text="अधिक जानकारी देखें", font=("times new roman", 14), bg="#004466", fg="#E0F7FA",
                   command=self.tuber, width=20).pack(pady=10)

        if disease == "मलेरिया (Malaria)":
            Button(details_window, text="अधिक जानकारी देखें", font=("times new roman", 14), bg="#004466", fg="#E0F7FA",
                   command=self.malaria, width=20).pack(pady=10)
            
        if disease == "डेंगू बुखार (Dengue Fever)":
            Button(details_window, text="अधिक जानकारी देखें", font=("times new roman", 14), bg="#004466", fg="#E0F7FA",
                    command=self.fever, width=20).pack(pady=10)
            
        if disease == "चेचक (Chickenpox)":
            Button(details_window, text="अधिक जानकारी देखें", font=("times new roman", 14), bg="#004466", fg="#E0F7FA",
                    command=self.chicken, width=20).pack(pady=10)

        if disease == "खसरा (Measles)":
            Button(details_window, text="अधिक जानकारी देखें", font=("times new roman", 14), bg="#004466", fg="#E0F7FA",
                    command=self.measles, width=20).pack(pady=10)


        Button(details_window, text="बंद करें", font=("times new roman", 14), bg="#004466", fg="#E0F7FA",
               command=details_window.destroy, width=10).pack(pady=15)

    def create_disease_buttons(self):
        diseases = [
            "क्षय रोग (Tuberculosis)", "मलेरिया (Malaria)", "डेंगू बुखार (Dengue Fever)",
            "चेचक (Chickenpox)", "खसरा (Measles)", "एचआईवी/एड्स (HIV/AIDS)",
            "सीओपीडी (COPD)", "ब्रोंकाइटिस (Bronchitis)", "मिर्गी (Epilepsy)",
            "अल्जाइमर रोग (Alzheimer's Disease)", "पार्किंसन रोग (Parkinson's Disease)",
            "मल्टीपल स्क्लेरोसिस (Multiple Sclerosis)", "जीईआरडी (GERD)",
            "पेप्टिक अल्सर (Peptic Ulcer)", "क्रोहन रोग (Crohn's Disease)",
            "अल्सरेटिव कोलाइटिस (Ulcerative Colitis)", "हाइपोथायरायडिज्म (Hypothyroidism)",
            "टाइफॉइड (Typhoid)", "ऑस्टियोआर्थराइटिस (Osteoarthritis)", "फाइब्रोमायल्जिया (Fibromyalgia)"
        ]

        x_left, x_right = 150, 800
        y_pos = 200

        for i, disease in enumerate(diseases):
            x_pos = x_left if i < 10 else x_right
            Button(self.root, text=disease, font=("Helvetica", 14, "bold"), fg="#E0F7FA", bg="#004466",
                   activebackground="#FFD700", activeforeground="#00192d", bd=0, width=30,
                   command=lambda d=disease: self.show_details(d)).place(x=x_pos, y=y_pos + (40 * (i % 10)))


    def tuber(self):
        subprocess.Popen(["python", "tuberculosis.py"])

    def malaria(self):
        subprocess.Popen(["python", "malaria.py"])

    def fever(self):
        subprocess.Popen(["python", "dengu.py"])

    def chicken(self):
        subprocess.Popen(["python", "chickenpox.py"])

    def measles(self):
        subprocess.Popen(["python", "measles.py"])

if __name__ == "__main__":
    root = Tk()
    Symp(root)
    root.mainloop()
