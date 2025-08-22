import tkinter as tk
from tkinter import messagebox
import random

# Create the main window
window = tk.Tk()
window.title("🎯 Guess the Number Game!")
window.geometry("550x350")
window.configure(bg='lightblue')

# Game variables
secret_number = random.randint(1, 100)
attempts = 0

# Function to start a new game
def new_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    result_label.config(text="Make your guess!", fg='black')
    attempts_label.config(text="Attempts: 0")
    entry_guess.delete(0, tk.END)

# Function to check the guess 
def check_guess():
    global attempts, secret_number 
    try:
        # Get the player's guess
        guess = int(entry_guess.get())
        attempts += 1

        # Check if the guess is correct
        if guess == secret_number:
            messagebox.showinfo("🎉 Congratulations!", 
                                f"You got it! The number was {secret_number}!\n"
                                f"It took you {attempts} attempts.")
            new_game()
        elif guess < secret_number:
            result_label.config(text="📈 Too low! Try a higher number.", fg='red')
        else:
            result_label.config(text="📉 Too high! Try a lower number.", fg='red')

        # Update attempts counter
        attempts_label.config(text=f"Attempts: {attempts}")

        # Clear the entry box
        entry_guess.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

# Create and place widgets
title_label = tk.Label(window,
                       text="🎯 Guess the Number Game!",
                       font=('Arial', 16, 'bold'),
                       bg='lightblue',
                       fg='darkblue')
title_label.pack(pady=10)

instruction_label = tk.Label(window,
                             text="I'm thinking of a number between 1 and 100",
                             font=("Arial", 12),
                             bg="lightblue")
instruction_label.pack(pady=5)

# Entry widget for user input
entry_guess = tk.Entry(window,
                       font=('Arial', 14),
                       width=10,
                       justify='center')
entry_guess.pack(pady=10)

# Button to submit guess
guess_button = tk.Button(window,
                         text="Make Guess!",
                         font=('Arial', 12, 'bold'),
                         bg="green",
                         fg='white',
                         command=check_guess)
guess_button.pack(pady=5)

# Label to show results
result_label = tk.Label(window,
                        text="Make your guess!",
                        font=('Arial', 12, 'bold'),
                        bg="lightblue")
result_label.pack(pady=10)

# Label to show attempts
attempts_label = tk.Label(window,
                          text="Attempts: 0",
                          font=('Arial', 10),
                          bg="lightblue")
attempts_label.pack(pady=5)

# Button for new game
new_game_button = tk.Button(window,
                            text="New Game",
                            font=('Arial', 10),
                            bg='orange',
                            fg='white',
                            command=new_game)
new_game_button.pack(pady=10)

# Allow enter key to submit guess
window.bind('<Return>', lambda event: check_guess())

# Start the main loop
window.mainloop()
