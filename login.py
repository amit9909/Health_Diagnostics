from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import os  # Added for flexible path handling


class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")

        # Load and resize background image
        bg_path = os.path.join(r"D:\Health_diagnostic\images\bg1.jpg")
        img = Image.open(bg_path).resize((1550, 800), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)

        # Background Label
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        frame = Frame(self.root, bg="#00192d")
        frame.place(x=300, y=50, width=850, height=60)  # Adjusted y-position

        register_lbl = Label(frame, text="Welcome to Health Diagnostic - Your Personalized Health Assitant", 
                     font=("times new roman", 20, "bold"), 
                     fg="#3B82F6", bg="#00192d")
        register_lbl.place(x=30, y=5)



        # Frame with Blending Effect
        frame = Frame(self.root, bg="#00192d")  # Dark Blue shade for better contrast
        frame.place(x=510, y=170, width=340, height=450)

        # Icon Image
        icon_path = os.path.join(r"D:\Health_diagnostic\images\icon2.png")
        img1 = Image.open(icon_path).resize((100, 100), Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        lblimg1 = Label(self.root, image=self.photoimage1, bg="#00192d")
        lblimg1.place(x=650, y=175, width=80, height=80)

        # "Get Started" Title
        get_str = Label(frame, text="Get Started", font=("times new roman", 20, "bold"), fg="brown", bg="#00192d")
        get_str.place(x=95, y=100)

        # Username
        username = Label(frame, text="Username or e-mail", font=("times new roman", 20, "bold"), fg="gray", bg="#00192d")
        username.place(x=70, y=145)

        self.txtuser = ttk.Entry(frame, font=("times new roman", 20, "bold"))
        self.txtuser.place(x=40, y=180, width=270)

        # Password
        password = Label(frame, text="Password", font=("times new roman", 20, "bold"), fg="gray", bg="#00192d")
        password.place(x=70, y=225)

        self.txtpass = ttk.Entry(frame, font=("times new roman", 20, "bold"))
        self.txtpass.place(x=40, y=260, width=270)

        # Small Icon Images
        img2 = Image.open(icon_path).resize((25, 25), Image.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img2)
        lblimg2 = Label(self.root, image=self.photoimage2, bg="#00192d")
        lblimg2.place(x=540, y=315, width=35, height=35)

        img3_path = os.path.join(r"D:\Health_diagnostic\images\icon3.jpeg")
        img3 = Image.open(img3_path).resize((25, 25), Image.LANCZOS)
        self.photoimage3 = ImageTk.PhotoImage(img3)
        lblimg3 = Label(self.root, image=self.photoimage3, bg="#00192d")
        lblimg3.place(x=540, y=395, width=35, height=35)

        # Buttons
        loginbtn = Button(frame, text="Login", font=("times new roman", 15, "bold"), bd=3, relief=RIDGE,
                          fg="pink", bg="#00192d", activeforeground="black", activebackground="light green")
        loginbtn.place(x=110, y=315, width=120, height=30)

        # ✅ Fixed: Added command=self.register_window
        regbtn = Button(frame, text="Create new account", command=self.register_window, 
                        font=("times new roman", 12, "bold"), borderwidth=0, fg="white", bg="#00192d")
        regbtn.place(x=20, y=350, width=160)

        frgtbtn = Button(frame, text="Forgotten Password?",
                         font=("times new roman", 12, "bold"), borderwidth=0, bg="#00192d", fg="white")
        frgtbtn.place(x=20, y=378, width=160)

    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)


class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Register")
        self.root.geometry("1600x900+0+0")
    


        ##################################variables#############################
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_securityQ = StringVar()
        self.var_SecurityA = StringVar()
        self.var_pass = StringVar()
        self.var_confpass = StringVar()

        # Load the image
        original_image = Image.open(r"D:\Health_diagnostic\images\reg2.jpeg")
        resized_image = original_image.resize((1530, 720), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(resized_image)
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        ########################### Left image
        original_image = Image.open(r"D:\Health_diagnostic\images\reg4.jpeg")
        resized_image = original_image.resize((1530, 720), Image.LANCZOS)
        self.bg1 = ImageTk.PhotoImage(resized_image)
        left_lbl = Label(self.root, image=self.bg1)
        left_lbl.place(x=50, y=100, width=470, height=550)

        frame = Frame(self.root, bg="white")
        frame.place(x=510, y=100, width=600, height=550)

        register_lbl = Label(frame, text="REGISTER HERE..", font=("times new roman", 20, "bold"), fg="green", bg="white")
        register_lbl.place(x=20, y=20)

        # First Name
        fname = Label(frame, text="First Name", font=("times new roman", 15, "bold"), fg="black", bg="white")
        fname.place(x=50, y=100)
        self.txt_fname = ttk.Entry(frame, textvariable=self.var_fname, font=("times new roman", 15, "bold"))
        self.txt_fname.place(x=50, y=130, width=250)

        # Last Name
        lname = Label(frame, text="Last Name", font=("times new roman", 15, "bold"), fg="black", bg="white")
        lname.place(x=330, y=100)
        self.txt_lname = ttk.Entry(frame, textvariable=self.var_lname, font=("times new roman", 15, "bold"))
        self.txt_lname.place(x=330, y=130, width=250)

         ##########################2row
        contact = Label(frame, text="Contact", font=("times new roman", 15, "bold"), fg="black", bg="white")
        contact.place(x=50, y=170)
        self.txt_contact = ttk.Entry(frame, textvariable=self.var_contact, font=("times new roman", 15, "bold"))
        self.txt_contact.place(x=50, y=200, width=250)

        email = Label(frame, text="Email", font=("times new roman", 15, "bold"), fg="black", bg="white")
        email.place(x=330, y=170)
        self.txt_email = ttk.Entry(frame, textvariable=self.var_email, font=("times new roman", 15, "bold"))
        self.txt_email.place(x=330, y=200, width=250)

        ###############row 3
        security_Q = Label(frame, text="Security Question", font=("times new roman", 15, "bold"), fg="black", bg="white")
        security_Q.place(x=50, y=240)

        self.combo_security_Q = ttk.Combobox(frame, textvariable=self.var_securityQ, font=("times new roman", 15, "bold"), state="readonly")
        self.combo_security_Q["values"] = ("Select", "Your Birth Place", "Your Girlfriend Name", "Your Pet Name")
        self.combo_security_Q.place(x=50, y=270, width=250)
        self.combo_security_Q.current(0)

        security_A = Label(frame, text="Security Answer", font=("times new roman", 15, "bold"), fg="black", bg="white")
        security_A.place(x=330, y=240)

        self.txt_security = ttk.Entry(frame, textvariable=self.var_SecurityA, font=("times new roman", 15, "bold"))
        self.txt_security.place(x=330, y=270, width=250)

        ##############################4th row
        password = Label(frame, text="Password", font=("times new roman", 15, "bold"), fg="black", bg="white")
        password.place(x=50, y=310)

        self.txt_password = ttk.Entry(frame, textvariable=self.var_pass, show="*", font=("times new roman", 15, "bold"))
        self.txt_password.place(x=50, y=340, width=250)

        confirm_password = Label(frame, text="Confirm Password", font=("times new roman", 15, "bold"), fg="black", bg="white")
        confirm_password.place(x=330, y=310)

        self.txt_confirm_password = ttk.Entry(frame, textvariable=self.var_confpass, show="*", font=("times new roman", 15, "bold"))
        self.txt_confirm_password.place(x=330, y=340, width=250)

        ##################### check button
        self.var_check = IntVar()
        Checkbtn = Checkbutton(frame, variable=self.var_check, text="I Agree The Terms & Conditions", font=("times new roman", 13, "bold"), onvalue=1, offvalue=0)
        Checkbtn.place(x=50, y=390)

        ##################buttons
       
        img = Image.open(r"D:\Health_diagnostic\images\btn 1.png")
        img = img.resize((200, 50), Image.LANCZOS)
        self.photoimage = ImageTk.PhotoImage(img)
        b1 = Button(frame, image=self.photoimage,  borderwidth=0, cursor="hand2", font=("times new roman", 15, "bold"))
        b1.place(x=10, y=440, width=200)

        img1 = Image.open(r"D:\Health_diagnostic\images\login.jpeg")
        img1 = img1.resize((200, 50), Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        b2 = Button(frame, image=self.photoimage1, borderwidth=0, cursor="hand2", font=("times new roman", 15, "bold"))
        b2.place(x=300, y=440, width=200)


   

    

if __name__ == "__main__":
    root = Tk()
    app = Login_Window(root)
    root.mainloop()