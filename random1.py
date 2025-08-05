import tkinter as tk
from tkinter import messagebox
import random

# Generate a random number at the start
number_to_guess = random.randint(1, 100)
attempts = 0

# Function to handle the guess
def check_guess():
    global attempts
    guess = entry_guess.get()
    
    if not guess.isdigit():
        messagebox.showerror("Invalid Input", "Please enter a valid number.")
        return
    
    guess = int(guess)
    attempts += 1

    if guess < number_to_guess:
        label_feedback.config(text="Too low! Try again.")
    elif guess > number_to_guess:
        label_feedback.config(text="Too high! Try again.")
    else:
        messagebox.showinfo("Congratulations!", f"You guessed it right in {attempts} attempts!")
        reset_game()

# Function to reset the game
def reset_game():
    global number_to_guess, attempts
    number_to_guess = random.randint(1, 100)
    attempts = 0
    entry_guess.delete(0, tk.END)
    label_feedback.config(text="")

# GUI setup
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("300x250")
root.resizable(False, False)

tk.Label(root, text="🎯 Guess a number between 1 and 100", font=("Arial", 12)).pack(pady=10)

entry_guess = tk.Entry(root, font=("Arial", 14), justify='center')
entry_guess.pack(pady=5)

btn_guess = tk.Button(root, text="Submit Guess", command=check_guess, font=("Arial", 12), bg="lightgreen")
btn_guess.pack(pady=10)

label_feedback = tk.Label(root, text="", font=("Arial", 12))
label_feedback.pack(pady=10)

btn_reset = tk.Button(root, text="Reset Game", command=reset_game, font=("Arial", 10), bg="lightgray")
btn_reset.pack()

root.mainloop()