import tkinter as tk
import random

# Game logic
def play(choice):
    options = ["Rock", "Paper", "Scissors"]
    computer = random.choice(options)

    if choice == computer:
        result = "It's a Draw! 🤝"
        color = "blue"
    elif (choice == "Rock" and computer == "Scissors") or \
         (choice == "Paper" and computer == "Rock") or \
         (choice == "Scissors" and computer == "Paper"):
        result = "🎉 You Win!"
        color = "green"
    else:
        result = "💻 Computer Wins!"
        color = "red"

    # Update label with colorful result
    label_result.config(
        text=f"You: {choice} {emoji(choice)}\nComputer: {computer} {emoji(computer)}\n{result}",
        fg=color
    )

# Add emojis for fun
def emoji(choice):
    if choice == "Rock":
        return "🪨"
    elif choice == "Paper":
        return "📄"
    elif choice == "Scissors":
        return "✂️"

# GUI setup
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x300")
root.configure(bg="black")

label_title = tk.Label(root, text="Rock 🪨 Paper 📄 Scissors ✂️",
                       font=("Arial", 16, "bold"), fg="yellow", bg="black")
label_title.pack(pady=10)

label_result = tk.Label(root, text="Make your choice 👇",
                        font=("Arial", 14), fg="white", bg="black")
label_result.pack(pady=20)

# Buttons
for option in ["Rock", "Paper", "Scissors"]:
    btn = tk.Button(root, text=f"{option} {emoji(option)}", font=("Arial", 14, "bold"),
                    width=15, bg="gray20", fg="white",
                    command=lambda c=option: play(c))
    btn.pack(pady=5)

root.mainloop()
