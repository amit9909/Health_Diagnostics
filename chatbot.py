import tkinter as tk
from tkinter import scrolledtext, simpledialog, messagebox
from datetime import datetime

# Sample disease responses
disease_responses = {
    "cold": "If you have a cold, try to rest, stay hydrated, and use over-the-counter medications like paracetamol.",
    "fever": "For fever, stay hydrated, take rest, and consider medications like acetaminophen.",
    "diabetes": "Diabetes management includes a healthy diet, regular exercise, and medications if prescribed by a doctor.",
    "headache": "For headaches, stay hydrated, rest, and try over-the-counter pain relief like ibuprofen.",
    "flu": "For flu, get plenty of rest, stay hydrated, and use fever-reducing medications if needed.",
    "asthma": "For asthma, use your inhaler, avoid triggers, and consult a doctor if symptoms worsen."
}

# Sample diet plans
diet_plans = {
    "weight loss": "Include more lean proteins, vegetables, and fruits. Avoid processed food and sugary drinks.",
    "muscle gain": "Increase protein intake (chicken, eggs, lentils), and add strength training exercises.",
    "balanced": "Eat a balanced diet of whole grains, fruits, vegetables, and lean proteins.",
    "low carb": "Focus on proteins, healthy fats, and non-starchy vegetables. Limit sugar and refined carbs."
}

# Initialize GUI
root = tk.Tk()
root.title("Health & Diet Chatbot Assistant")
root.geometry("900x500")

# Chat display
chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=100, height=20, state='disabled', bg="white", fg="black", font=("Arial", 12))
chat_display.pack(pady=10)

# User input field
user_input = tk.Entry(root, width=100, font=("Arial", 12))
user_input.pack(pady=5)

# Function to display messages in the chat window
def display_message(message):
    chat_display.config(state='normal')
    chat_display.insert(tk.END, message + "\n")
    chat_display.config(state='disabled')
    chat_display.yview(tk.END)

# Function to handle user input and generate responses
def send_message():
    message = user_input.get().strip()
    if message:
        display_message(f"You: {message}")
        user_input.delete(0, tk.END)
        get_response(message)

# Function to provide AI response
def get_response(message):
    # Check for disease-related questions
    for disease in disease_responses:
        if disease in message.lower():
            response = disease_responses[disease]
            display_message(f"AI: {response}")
            return
    
    # Handle general questions
    if "diet" in message.lower():
        display_message(f"AI: Would you like to generate a custom diet plan? Click the button below.")
    elif "hi" in message.lower() or "hello" in message.lower():
        display_message("AI: Hello! How can I help you today?")
    elif "thank you" in message.lower():
        display_message("AI: You're welcome! Stay healthy. 😊")
    elif "categories" in message.lower():
        show_categories()
    else:
        display_message("AI: Sorry, I don't understand that. Can you clarify?")

# Function to show categories of diseases
def show_categories():
    categories = "\n➡️ Cold\n➡️ Fever\n➡️ Diabetes\n➡️ Headache\n➡️ Flu\n➡️ Asthma"
    display_message("AI: Here are some health issues I can help with:" + categories)

# Function to generate a diet plan
def generate_diet_plan():
    age = simpledialog.askinteger("Input", "Enter your age:")
    if age is None:
        return
    
    goal = simpledialog.askstring("Input", "What is your goal? (weight loss, muscle gain, balanced, low carb):")
    if goal:
        goal = goal.lower()
        if goal in diet_plans:
            plan = diet_plans[goal]
            display_message(f"AI: Based on your goal ({goal}) and age ({age}), here is your diet plan:\n{plan}")
        else:
            display_message("AI: Sorry, I don't have a diet plan for that goal.")
    else:
        display_message("AI: Please provide a valid goal.")

# Function to clear the chat window
def clear_chat():
    chat_display.config(state='normal')
    chat_display.delete(1.0, tk.END)
    chat_display.config(state='disabled')
    display_welcome_message()

# Function to display welcome message
def display_welcome_message():
    # Determine time of day for greeting
    current_hour = datetime.now().hour
    if current_hour < 12:
        greeting = "Good Morning!"
    elif current_hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"
    
    welcome_message = (
        f"{greeting} 🌟\n\n"
        "Welcome to the Health & Diet AI Assistant! 😊\n"
        "I can help you with the following:\n"
        "➡️ Provide advice on common diseases.\n"
        "➡️ Generate a customized diet plan.\n"
        "➡️ Answer health-related questions.\n\n"
        "Type 'categories' to see the list of diseases I can help with or ask a question!"
    )
    
    display_message(welcome_message)

# Send button
send_button = tk.Button(root, text="Send", bg="green", fg="white", font=("Arial", 12, "bold"), command=send_message)
send_button.pack(pady=5)

# Generate Diet Plan button
diet_button = tk.Button(root, text="Generate Diet Plan", bg="blue", fg="white", font=("Arial", 12, "bold"), command=generate_diet_plan)
diet_button.pack(pady=5)

# Clear Chat button
clear_button = tk.Button(root, text="Clear Chat", bg="red", fg="white", font=("Arial", 12, "bold"), command=clear_chat)
clear_button.pack(pady=5)

# Show welcome message on start
display_welcome_message()

# Start the main event loop
root.mainloop()
