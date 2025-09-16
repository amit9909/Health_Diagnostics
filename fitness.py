import tkinter as tk
from tkinter import messagebox, ttk

def calculate_plan():
    try:
        age = int(age_entry.get())
        gender = gender_var.get()
        height = float(height_entry.get()) / 100
        weight = float(weight_entry.get())
        activity = activity_var.get()
        goal = goal_var.get()
        diet_preference = diet_var.get()

        if not (age and gender and height and weight and activity and goal and diet_preference):
            messagebox.showerror("Error", "Please fill all fields.")
            return

        # BMI Calculation
        bmi = weight / (height ** 2)
        bmi_category = get_bmi_category(bmi)

        # BMR Calculation
        if gender == 'Male':
            bmr = 88.36 + (13.4 * weight) + (4.8 * (height * 100)) - (5.7 * age)
        else:
            bmr = 447.6 + (9.2 * weight) + (3.1 * (height * 100)) - (4.3 * age)

        # Activity Factor
        activity_factor = {
            'Sedentary': 1.2,
            'Lightly Active': 1.375,
            'Moderately Active': 1.55,
            'Very Active': 1.725,
            'Super Active': 1.9
        }
        daily_calories = bmr * activity_factor[activity]

        if goal == 'Weight Loss':
            daily_calories -= 500
        elif goal == 'Muscle Gain':
            daily_calories += 500

        generate_plan(daily_calories, goal, bmi, bmi_category, diet_preference)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid values.")

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

def generate_plan(calories, goal, bmi, bmi_category, diet_preference):
    result_window = tk.Toplevel(root)
    result_window.title("Your Personalized Plan")
    result_window.geometry("700x600")
    result_window.configure(bg="#f0f0f0")

    tk.Label(result_window, text=f"Goal: {goal}", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=5)
    tk.Label(result_window, text=f"Daily Calories: {int(calories)} kcal", font=("Arial", 16), bg="#f0f0f0").pack(pady=5)
    tk.Label(result_window, text=f"BMI: {round(bmi, 2)} ({bmi_category})", font=("Arial", 16), bg="#f0f0f0").pack(pady=5)

    recommendation = get_health_recommendation(bmi_category)
    tk.Label(result_window, text="Health Recommendation:", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=5)
    tk.Label(result_window, text=recommendation, font=("Arial", 14), bg="#f0f0f0", wraplength=500, justify="left").pack(pady=5)

    # Diet Plan Table
    tk.Label(result_window, text="Diet Plan:", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=5)

    diet_plan = get_diet_plan(diet_preference)
    table = ttk.Treeview(result_window, columns=("Meal", "Item", "Calories", "Protein", "Fats", "Carbs"), show="headings", height=8)
    table.pack(padx=10, pady=5)

    # Define column headings
    table.heading("Meal", text="Meal", anchor="center")
    table.heading("Item", text="Item", anchor="center")
    table.heading("Calories", text="Calories (kcal)", anchor="center")
    table.heading("Protein", text="Protein (g)", anchor="center")
    table.heading("Fats", text="Fats (g)", anchor="center")
    table.heading("Carbs", text="Carbs (g)", anchor="center")

    for meal in diet_plan:
        table.insert("", "end", values=meal)

    # 🔥 New Buttons for Nutritionist and Health Care
    tk.Button(
        result_window,
        text="Consult a Nutritionist",
        command=consult_nutritionist,
        bg="#2196F3", fg="white", font=("Arial", 14), width=20
    ).pack(pady=10)

    tk.Button(
        result_window,
        text="Personal Health Care",
        command=personal_health_care,
        bg="#FF5722", fg="white", font=("Arial", 14), width=20
    ).pack(pady=5)

def consult_nutritionist():
    messagebox.showinfo("Consultation", "Redirecting to a Nutritionist... (Feature under development)")

def personal_health_care():
    messagebox.showinfo("Health Care", "Opening Personal Health Care options... (Feature under development)")

def get_health_recommendation(bmi_category):
    if bmi_category == "Underweight":
        return "Increase calorie intake and add strength training."
    elif bmi_category == "Normal weight":
        return "Maintain your current balanced diet and exercise routine."
    elif bmi_category == "Overweight":
        return "Reduce calorie intake and increase physical activity."
    else:
        return "Consult a healthcare professional for a tailored plan."

def get_diet_plan(diet_preference):
    if diet_preference == "Vegetarian":
        return [
            ("Breakfast", "Oats with fruits and nuts", 300, 8, 5, 45),
            ("Snack", "Greek yogurt and almonds", 200, 10, 7, 20),
            ("Lunch", "Lentils, brown rice, and vegetables", 400, 15, 6, 50),
            ("Dinner", "Grilled tofu with quinoa and salad", 350, 18, 8, 40)
        ]
    else:
        return [
            ("Breakfast", "Eggs, whole wheat toast, and fruit", 350, 20, 10, 30),
            ("Snack", "Greek yogurt and nuts", 200, 10, 7, 20),
            ("Lunch", "Chicken breast, brown rice, and vegetables", 500, 40, 8, 45),
            ("Dinner", "Grilled salmon, quinoa, and broccoli", 400, 35, 12, 30)
        ]

# GUI Design
root = tk.Tk()
root.title("Personalized Diet & Fitness Plan")
root.state('zoomed')  
root.configure(bg="#ffffff")

tk.Label(root, text="Enter Your Details", font=("Arial", 24, "bold"), bg="#ffffff").pack(pady=15)

# Age
tk.Label(root, text="Age:", font=("Arial", 16), bg="#ffffff").pack()
age_entry = ttk.Entry(root, font=("Arial", 16), width=30)
age_entry.pack(pady=5)

# Gender
tk.Label(root, text="Gender:", font=("Arial", 16), bg="#ffffff").pack()
gender_var = tk.StringVar()
ttk.Combobox(root, textvariable=gender_var, values=["Male", "Female"], state="readonly", width=28).pack(pady=5)

# Height
tk.Label(root, text="Height (cm):", font=("Arial", 16), bg="#ffffff").pack()
height_entry = ttk.Entry(root, font=("Arial", 16), width=30)
height_entry.pack(pady=5)

# Weight
tk.Label(root, text="Weight (kg):", font=("Arial", 16), bg="#ffffff").pack()
weight_entry = ttk.Entry(root, font=("Arial", 16), width=30)
weight_entry.pack(pady=5)

# Activity Level
tk.Label(root, text="Activity Level:", font=("Arial", 16), bg="#ffffff").pack()
activity_var = tk.StringVar()
ttk.Combobox(root, textvariable=activity_var, values=["Sedentary", "Lightly Active", "Moderately Active", "Very Active", "Super Active"], state="readonly", width=28).pack(pady=5)

# Goal
tk.Label(root, text="Goal:", font=("Arial", 16), bg="#ffffff").pack()
goal_var = tk.StringVar()
ttk.Combobox(root, textvariable=goal_var, values=["Weight Loss", "Muscle Gain", "Maintain Weight"], state="readonly", width=28).pack(pady=5)

# Diet Preference
tk.Label(root, text="Diet Preference:", font=("Arial", 16), bg="#ffffff").pack()
diet_var = tk.StringVar()
ttk.Combobox(root, textvariable=diet_var, values=["Vegetarian", "Non-Vegetarian"], state="readonly", width=28).pack(pady=5)

# Generate Button
tk.Button(root, text="Generate Plan", command=calculate_plan, bg="#4CAF50", fg="white", font=("Arial", 16), width=20).pack(pady=10)

root.mainloop()
