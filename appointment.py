from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import random
from datetime import datetime, timedelta

class AppointmentBooking:
    def __init__(self, root):
        self.root = root
        self.root.title("Doctor Appointment Booking")
        self.root.geometry("1200x700+100+50")
        self.root.configure(bg="#f4f4f9")

        # Background Image
        bg_path = os.path.join(r"D:\Health_diagnostic\images\mainbg1.jpg")
        img = Image.open(bg_path).resize((1400, 850), Image.Resampling.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)

        self.bg_img = Label(self.root, image=self.bg)
        self.bg_img.place(x=0, y=0, relwidth=1, relheight=1)

        # Title Label
        title_label = Label(self.root, text="Book Your Appointment", 
                            font=("Arial", 24, "bold"), 
                            bg="#003366", fg="white", padx=20, pady=10)
        title_label.place(x=400, y=12, width=600)

        # Define Locations and Specialties
        self.locations = ["Lucknow", "Delhi", "Mumbai", "Gorakhpur", "Basti", 
                          "Bahraich", "Saleempur", "Devariya", "Gonda", "Barabanki"]
        self.specialties = ["ENT", "Heart", "Cardiology", "Neurology", "Orthopedic", 
                            "General", "Skin", "Diabetes", "Dentist", "Pediatrics"]

        # Generate Doctor Data
        self.doctors = self.generate_doctors()
        self.filtered_doctors = self.doctors
        self.selected_date = StringVar()

        # Search and Filter Frame
        search_frame = Frame(self.root, bg="#e0f7fa", bd=2, relief=RIDGE)
        search_frame.place(x=40, y=90, width=1300, height=60)

        Label(search_frame, text="Search Doctor:", font=("Arial", 14), bg="#e0f7fa").place(x=10, y=15)
        self.search_entry = Entry(search_frame, font=("Arial", 14), width=25)
        self.search_entry.place(x=140, y=15)

        search_btn = Button(search_frame, text="Search", command=self.search_doctors, bg="#007bff", fg="white", width=10)
        search_btn.place(x=430, y=15)

        Label(search_frame, text="Specialty:", font=("Arial", 14), bg="#e0f7fa").place(x=520, y=15)
        self.specialty_combobox = ttk.Combobox(search_frame, font=("Arial", 14), state="readonly", width=20)
        self.specialty_combobox['values'] = ["All"] + self.specialties
        self.specialty_combobox.set("All")
        self.specialty_combobox.place(x=620, y=15)

        Label(search_frame, text="Location:", font=("Arial", 14), bg="#e0f7fa").place(x=880, y=15)
        self.location_combobox = ttk.Combobox(search_frame, font=("Arial", 14), state="readonly", width=15)
        self.location_combobox['values'] = ["All"] + self.locations
        self.location_combobox.set("All")
        self.location_combobox.place(x=980, y=15)

        filter_btn = Button(search_frame, text="Filter", command=self.filter_doctors, bg="#007bff", fg="white", width=10)
        filter_btn.place(x=1200, y=15)

        # Doctor List Frame
        doctor_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        doctor_frame.place(x=50, y=190, width=750, height=550)

        Label(doctor_frame, text="Available Doctors", font=("Arial", 18, "bold"), bg="#003366", fg="white").pack(side=TOP, fill=X)

        self.doctor_listbox = Listbox(doctor_frame, font=("Arial", 12), height=22)
        self.doctor_listbox.pack(fill=BOTH, padx=5, pady=5)

        book_btn = Button(doctor_frame, text="Book Appointment", command=self.book_appointment, bg="#28a745", fg="white", width=40)
        book_btn.pack(pady=8)

        # Appointment Frame
        appointment_frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        appointment_frame.place(x=850, y=190, width=450, height=550)

        Label(appointment_frame, text="Your Appointments", font=("Arial", 18, "bold"), bg="#003366", fg="white").pack(side=TOP, fill=X)

        self.appointment_listbox = Listbox(appointment_frame, font=("Arial", 12), height=12)
        self.appointment_listbox.pack(fill=BOTH, padx=5, pady=5)

        remove_btn = Button(appointment_frame, text="Remove", command=self.remove_appointment, bg="#dc3545", fg="white", width=20)
        remove_btn.pack(pady=5)

        # Date Picker
        dates = [(datetime.today() + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(7)]
        self.selected_date.set(dates[0])

        Label(appointment_frame, text="Select Date:", font=("Arial", 14)).pack()
        self.date_picker = ttk.Combobox(appointment_frame, values=dates, textvariable=self.selected_date, font=("Arial", 14), state="readonly")
        self.date_picker.pack()

        # Payment Buttons
        Label(appointment_frame, text="Choose Payment Method:", font=("Arial", 14)).pack(pady=8)

        self.paytm_btn = Button(appointment_frame, text="Paytm", command=self.pay_with_paytm, bg="#03A9F4", fg="white", width=15)
        self.paytm_btn.pack(pady=4)

        self.gpay_btn = Button(appointment_frame, text="Google Pay", command=self.pay_with_gpay, bg="#4CAF50", fg="white", width=15)
        self.gpay_btn.pack(pady=4)

        self.phonepe_btn = Button(appointment_frame, text="PhonePe", command=self.pay_with_phonepe, bg="#673AB7", fg="white", width=15)
        self.phonepe_btn.pack(pady=4)

        # Load Doctors
        self.show_doctors()

    def generate_doctors(self):
        doctors = []
        for specialty in self.specialties:
            for _ in range(5):
                location = random.choice(self.locations)
                name = f"Dr. {random.choice(['Sharma', 'Verma', 'Gupta', 'Malhotra'])} ({specialty})"
                fees = random.randint(400, 1500)
                experience = random.randint(2, 30)
                address = f"{random.randint(1, 100)}, Market Road, {location}"
                timings = f"{random.randint(9, 12)} AM - {random.randint(1, 5)} PM"
                doctors.append({"name": name, "specialty": specialty, "location": location, 
                                "fees": fees, "experience": experience, "address": address, "timings": timings})
        return doctors

    def show_doctors(self):
        self.doctor_listbox.delete(0, END)
        for doctor in self.filtered_doctors:
            self.doctor_listbox.insert(END, f"{doctor['name']} - ₹{doctor['fees']} - {doctor['timings']} at {doctor['address']}")

    def search_doctors(self):
        query = self.search_entry.get().lower()
        self.filtered_doctors = [d for d in self.doctors if query in d["name"].lower()]
        self.show_doctors()

    def filter_doctors(self):
        specialty = self.specialty_combobox.get()
        location = self.location_combobox.get()
        self.filtered_doctors = [d for d in self.doctors if (specialty == "All" or d["specialty"] == specialty) and (location == "All" or d["location"] == location)]
        self.show_doctors()

    def book_appointment(self):
        selected = self.doctor_listbox.curselection()
        if selected:
            doctor = self.filtered_doctors[selected[0]]
            self.appointment_listbox.insert(END, f"{doctor['name']} on {self.selected_date.get()}")

    def remove_appointment(self):
        selected = self.appointment_listbox.curselection()
        if selected:
            self.appointment_listbox.delete(selected)

    def pay_with_paytm(self):
        messagebox.showinfo("Payment", "Redirecting to Paytm...")

    def pay_with_gpay(self):
        messagebox.showinfo("Payment", "Redirecting to Google Pay...")

    def pay_with_phonepe(self):
        messagebox.showinfo("Payment", "Redirecting to PhonePe...")

# Run
if __name__ == "__main__":
    root = Tk()
    app = AppointmentBooking(root)
    root.mainloop()
