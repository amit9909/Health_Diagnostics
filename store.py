from tkinter import *
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import os

class MedicalStore:
    def __init__(self, root):
        self.root = root
        self.root.title("Medical Store")
        self.root.geometry("1550x800+0+0")

        # Background Image
        bg_path = os.path.join(r"D:\Health_diagnostic\images\mainbg1.jpg")
        img = Image.open(bg_path).resize((1550, 800), Image.Resampling.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)

        self.bg_img = Label(self.root, image=self.bg)
        self.bg_img.place(x=0, y=0, relwidth=1, relheight=1)

        # Title Frame
        frame = Frame(self.root, bg="#00192d")
        frame.place(x=200, y=20, width=1000, height=50)

        register_lbl = Label(frame, text="Welcome to Online Medical Store ( ऑनलाइन मेडिकल स्टोर में आपका स्वागत है 😊 )", 
                             font=("times new roman", 20, "bold"), 
                             fg="#FFD700", bg="#00192d")
        register_lbl.place(x=30, y=5)

        # Cart Variables
        self.cart = []
        self.total_price = 0

        # Product List
        self.medicines = [
    {
        "name": "Vitamin C 1",
        "price": 330,
        "discount": 14,
        "category": "Pain Relief"
    },
    {
        "name": "Miconazole 2",
        "price": 442,
        "discount": 28,
        "category": "Cancer"
    },
    {
        "name": "Simvastatin 3",
        "price": 988,
        "discount": 15,
        "category": "Cold & Flu"
    },
    {
        "name": "Vitamin C 4",
        "price": 368,
        "discount": 16,
        "category": "Heart Health"
    },
    {
        "name": "Ketoconazole 5",
        "price": 217,
        "discount": 7,
        "category": "Diabetes"
    },
    {
        "name": "Losartan 6",
        "price": 320,
        "discount": 16,
        "category": "Mental Health"
    },
    {
        "name": "Cetirizine 7",
        "price": 100,
        "discount": 8,
        "category": "Thyroid"
    },
    {
        "name": "Prednisolone 8",
        "price": 654,
        "discount": 29,
        "category": "Pain Relief"
    },
    {
        "name": "Aspirin 9",
        "price": 419,
        "discount": 28,
        "category": "Infection"
    },
    {
        "name": "Spironolactone 10",
        "price": 465,
        "discount": 20,
        "category": "Skin Care"
    },
    {
        "name": "Furosemide 11",
        "price": 379,
        "discount": 8,
        "category": "Supplements"
    },
    {
        "name": "Albuterol 12",
        "price": 415,
        "discount": 27,
        "category": "Pain Relief"
    },
    {
        "name": "Ketoconazole 13",
        "price": 875,
        "discount": 20,
        "category": "Digestive Health"
    },
    {
        "name": "Cough Syrup 14",
        "price": 886,
        "discount": 20,
        "category": "Supplements"
    },
     {
        "name": "Cough Syrup 16",
        "price": 341,
        "discount": 30,
        "category": "Thyroid"
    },
    {
        "name": "Clotrimazole 17",
        "price": 33,
        "discount": 14,
        "category": "Digestive Health"
    },
]

        self.filtered_medicines = self.medicines

        # Search Box
        search_frame = Frame(self.root, bg="#f5f5f5")
        search_frame.place(x=50, y=80, width=600, height=40)

        Label(search_frame, text="Search:", font=("times new roman", 14), bg="#f5f5f5").pack(side=LEFT, padx=10)
        self.search_entry = Entry(search_frame, font=("times new roman", 14), bg="white")
        self.search_entry.pack(side=LEFT, padx=5)
        search_btn = Button(search_frame, text="Search", command=self.search_medicines, bg="#007bff", fg="white", cursor="hand2")
        search_btn.pack(side=LEFT, padx=5)

        # Category Filter
        category_frame = Frame(self.root, bg="#f5f5f5")
        category_frame.place(x=750, y=80, width=500, height=40)

        Label(category_frame, text="Category:", font=("times new roman", 14), bg="#f5f5f5").pack(side=LEFT, padx=10)
        self.category_combobox = ttk.Combobox(category_frame, font=("times new roman", 14), state="readonly")
        self.category_combobox['values'] = ["All", "Pain Relief", "Infection", "Cold & Flu", "Supplements", "Diabetes", "Digestive Health"]
        self.category_combobox.set("All")
        self.category_combobox.pack(side=LEFT, padx=5)
        filter_btn = Button(category_frame, text="Filter", command=self.filter_by_category, bg="#007bff", fg="white", cursor="hand2")
        filter_btn.pack(side=LEFT, padx=5)

        # Product Display Frame
        self.product_frame = Frame(self.root, bg="#f5f5f5", bd=2, relief=RIDGE)
        self.product_frame.place(x=80, y=150, width=600, height=600)

        product_label = Label(self.product_frame, text="Available Medicines", font=("times new roman", 18, "bold"), bg="#003366", fg="white")
        product_label.pack(side=TOP, fill=X)

        self.show_products()

        # Cart Frame
        self.cart_frame = Frame(self.root, bg="#f5f5f5", bd=2, relief=RIDGE)
        self.cart_frame.place(x=750, y=150, width=500, height=600)

        cart_label = Label(self.cart_frame, text="Your Cart", font=("times new roman", 18, "bold"), bg="#003366", fg="white")
        cart_label.pack(side=TOP, fill=X)

        self.cart_listbox = Listbox(self.cart_frame, font=("times new roman", 14), height=18)
        self.cart_listbox.pack(fill=BOTH, padx=5, pady=5)

        self.total_label = Label(self.cart_frame, text=f"Total: ₹{self.total_price}", font=("times new roman", 16, "bold"))
        self.total_label.pack(pady=5)

        remove_btn = Button(self.cart_frame, text="Remove Item", command=self.remove_from_cart, bg="#dc3545", fg="white", width=15)
        remove_btn.pack(pady=5)

        payment_frame = Frame(self.cart_frame)
        payment_frame.pack(pady=5)

        online_btn = Button(payment_frame, text="Online Payment", command=self.online_payment, bg="#28a745", fg="white", width=15)
        online_btn.pack(side=LEFT, padx=5)

        cod_btn = Button(payment_frame, text="Cash on Delivery", command=self.cod_payment, bg="#ffc107", fg="black", width=15)
        cod_btn.pack(side=LEFT, padx=5)

    def show_products(self):
        for widget in self.product_frame.winfo_children()[1:]:
            widget.destroy()

        for product in self.filtered_medicines:
            frame = Frame(self.product_frame, bg="white", bd=1, relief=SOLID)
            frame.pack(fill=X, pady=2)

            name_label = Label(frame, text=product['name'], font=("times new roman", 14, "bold"), bg="white")
            name_label.pack(side=LEFT, padx=10)

            final_price = product['price'] - (product['price'] * product['discount'] / 100)
            price_label = Label(frame, text=f"₹{final_price:.2f}", font=("times new roman", 14), bg="white")
            price_label.pack(side=LEFT, padx=10)

            add_btn = Button(frame, text="Add", command=lambda p=product: self.add_to_cart(p))
            add_btn.pack(side=LEFT)

    def search_medicines(self):
        query = self.search_entry.get().lower()
        self.filtered_medicines = [m for m in self.medicines if query in m["name"].lower()]
        self.show_products()

    def filter_by_category(self):
        category = self.category_combobox.get()
        self.filtered_medicines = [m for m in self.medicines if category == "All" or m["category"] == category]
        self.show_products()

    def add_to_cart(self, product):
        final_price = product['price'] - (product['price'] * product['discount'] / 100)
        self.cart.append(final_price)
        self.cart_listbox.insert(END, f"{product['name']} - ₹{final_price:.2f}")
        self.update_total()

    def remove_from_cart(self):
        selected = self.cart_listbox.curselection()
        if selected:
            index = selected[0]
            del self.cart[index]
            self.cart_listbox.delete(index)
            self.update_total()

    def online_payment(self):
        messagebox.showinfo("Payment", "Redirecting to online payment portal...")

    def cod_payment(self):
        messagebox.showinfo("Payment", "Cash on Delivery selected.")

    def update_total(self):
        self.total_price = sum(self.cart)
        self.total_label.config(text=f"Total: ₹{self.total_price:.2f}")

if __name__ == "__main__":
    root = Tk()
    app = MedicalStore(root)
    root.mainloop()
