from tkinter import *
from tkinter import messagebox, ttk
from tkcalendar import DateEntry
from PIL import Image, ImageTk
import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import seaborn as sns
import pandas as pd
from reportlab.pdfgen import canvas
from tkinter.filedialog import asksaveasfilename

class Reports:
    def __init__(self, root):
        self.root = root
        self.root.title("Health Diagnostic - Reports & Analytics")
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
        frame.place(x=100, y=20, width=550, height=50)

        register_lbl = Label(frame, text="Health Diagnostic - Reports and Analytics", 
                             font=("times new roman", 20, "bold"), 
                             fg="#FFD700", bg="#00192d")
        register_lbl.place(x=30, y=5)

        # Sample Data for Reports and Analytics
        self.total_users = 120
        self.total_diagnoses = 350
        self.positive_diagnoses = 150

        # Sample Data for Pie Chart and Bar Graph
        self.disease_distribution = {
            'Diabetes': 40,
            'Heart Disease': 30,
            'Breast Cancer': 20,
            'Others': 10
        }
        self.monthly_diagnoses = [20, 30, 40, 25, 35, 30, 45, 40, 30, 20, 25, 30]

        # Sample Data for Correlation Heatmap
        self.disease_data = pd.DataFrame({
            'Diabetes': [1, 0, 1, 0, 0, 1, 1, 0, 1, 0],
            'Heart Disease': [0, 1, 1, 0, 1, 0, 0, 1, 1, 0],
            'Breast Cancer': [1, 0, 0, 1, 0, 1, 0, 0, 1, 0],
            'Others': [0, 1, 0, 1, 1, 0, 0, 1, 0, 1]
        })

        # Display Data Summary
        self.display_summary()

        # Filtering Options
        self.create_filters()

        # Create Charts
        self.create_pie_chart()
        self.create_bar_chart()
        self.create_trend_line()
        self.create_heatmap()

        # Export Buttons
        self.create_export_buttons()

    def display_summary(self):
        frame = Frame(self.root, bg="#00192d")
        frame.place(x=100, y=200, width=500, height=200)

        Label(frame, text=f"Total Users: {self.total_users}", font=("Arial", 14), fg="white", bg="#00192d").place(x=20, y=20)
        Label(frame, text=f"Total Diagnoses: {self.total_diagnoses}", font=("Arial", 14), fg="white", bg="#00192d").place(x=20, y=60)
        Label(frame, text=f"Positive Diagnoses: {self.positive_diagnoses} ({(self.positive_diagnoses/self.total_diagnoses)*100:.2f}%)", 
              font=("Arial", 14), fg="white", bg="#00192d").place(x=20, y=100)

    def create_filters(self):
        filter_frame = Frame(self.root, bg="#E0F7FA")
        filter_frame.place(x=100, y=450, width=500, height=100)

        Label(filter_frame, text="From:", font=("Arial", 12), bg="#E0F7FA").place(x=10, y=15)
        self.from_date = DateEntry(filter_frame, width=12, background="#00192d", foreground="white", borderwidth=2)
        self.from_date.place(x=60, y=15)

        Label(filter_frame, text="To:", font=("Arial", 12), bg="#E0F7FA").place(x=190, y=15)
        self.to_date = DateEntry(filter_frame, width=12, background="#00192d", foreground="white", borderwidth=2)
        self.to_date.place(x=220, y=15)

        Label(filter_frame, text="Disease:", font=("Arial", 12), bg="#E0F7FA").place(x=10, y=55)
        self.disease_filter = ttk.Combobox(filter_frame, values=list(self.disease_distribution.keys()), state="readonly")
        self.disease_filter.place(x=80, y=55)

        Button(filter_frame, text="Apply", command=self.apply_filters, bg="#00192d", fg="white", width=10).place(x=360, y=45)

    def apply_filters(self):
        selected_disease = self.disease_filter.get()
        if selected_disease:
            filtered_value = self.disease_distribution.get(selected_disease, 0)
            messagebox.showinfo("Filter Applied", f"{selected_disease}: {filtered_value} cases")

    def create_pie_chart(self):
        frame = Frame(self.root)
        frame.place(x=770, y=20, width=550, height=330)

        fig, ax = plt.subplots(figsize=(4, 3))
        ax.pie(self.disease_distribution.values(), labels=self.disease_distribution.keys(), autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
        ax.set_title('Disease Distribution')

        canvas = FigureCanvasTkAgg(fig, frame)
        canvas.get_tk_widget().pack()

    def create_bar_chart(self):
        fig, ax = plt.subplots(figsize=(5, 4))
        sns.barplot(
            x=list(self.disease_distribution.keys()), 
            y=list(self.disease_distribution.values()), 
            hue=list(self.disease_distribution.keys()),  # Assign hue to x values
            palette='viridis', 
            legend=False, 
            ax=ax
        )
        ax.set_title("Disease Distribution (Bar Chart)")
        ax.set_ylabel("Number of Cases")
        ax.set_xlabel("Disease")

        canvas = FigureCanvasTkAgg(fig, master=self.root)
        canvas.draw()
        canvas.get_tk_widget().place(x=770, y=370, width=550, height=370)


    def create_trend_line(self):
        pass
    
    def create_heatmap(self):
        pass

    def create_export_buttons(self):
        pass
    
    def export_to_pdf(self):
        pass
    
    def export_to_excel(self):
        pass

if __name__ == "__main__":
    root = Tk()
    app = Reports(root)
    root.mainloop()
