import tkinter as tk
import random
import winsound

WIDTH = 500
HEIGHT = 620
ROUND_TIME = 3  # seconds

BG = "#020617"
ACCENT = "#22d3ee"
GOOD = "#22c55e"
BAD = "#ef4444"
CARD = "#020617"

player_score = 0
computer_score = 0
time_left = ROUND_TIME
computer_choice = None
timer_job = None

def beep(freq, dur):
    winsound.Beep(freq, dur)

def start_round():
    global time_left, computer_choice
    computer_choice = random.choice(["Rock", "Paper", "Scissors"])
    time_left = ROUND_TIME
    update_timer()
    result_label.config(text="GO!", fg=ACCENT)
    player_choice_label.config(text="👤 —")
    computer_choice_label.config(text="🤖 ?")
    run_timer()

def run_timer():
    global time_left, timer_job

    if time_left <= 0:
        timeout()
        return

    timer_label.config(text=f"⏱ {time_left}")
    time_left -= 1
    timer_job = root.after(1000, run_timer)

def update_timer():
    timer_label.config(text=f"⏱ {time_left}")

def stop_timer():
    global timer_job
    if timer_job:
        root.after_cancel(timer_job)
        timer_job = None

def player_move(choice):
    global player_score, computer_score

    if time_left <= 0:
        return

    stop_timer()
    beep(900, 80)

    player_choice_label.config(text=f"👤 {choice}")
    computer_choice_label.config(text=f"🤖 {computer_choice}")

    if choice == computer_choice:
        result("DRAW 🤝", ACCENT)

    elif (
        (choice == "Rock" and computer_choice == "Scissors") or
        (choice == "Paper" and computer_choice == "Rock") or
        (choice == "Scissors" and computer_choice == "Paper")
    ):
        player_score += 1
        beep(1400, 150)
        result("YOU WIN ⚡", GOOD)

    else:
        computer_score += 1
        beep(400, 250)
        result("YOU LOSE 💀", BAD)

    update_score()
    root.after(1500, start_round)

def timeout():
    global computer_score
    computer_choice_label.config(text=f"🤖 {computer_choice}")
    result("TOO SLOW ⌛", BAD)
    computer_score += 1
    beep(300, 300)
    update_score()
    root.after(1500, start_round)

def result(text, color):
    result_label.config(text=text, fg=color)
    flash_screen(color)

def flash_screen(color):
    root.config(bg=color)
    root.after(100, lambda: root.config(bg=BG))

def update_score():
    score_label.config(
        text=f"Player {player_score} : {computer_score} Computer"
    )

root = tk.Tk()
root.title("RPS Reaction Duel")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.config(bg=BG)
root.resizable(False, False)

title = tk.Label(
    root,
    text="RPS ⚡ Reaction Duel",
    font=("Segoe UI", 22, "bold"),
    bg=BG, fg=ACCENT
)
title.pack(pady=15)

timer_label = tk.Label(
    root,
    text="⏱ 3",
    font=("Segoe UI", 28, "bold"),
    bg=BG, fg=ACCENT
)
timer_label.pack(pady=5)

score_label = tk.Label(
    root,
    text="Player 0 : 0 Computer",
    font=("Segoe UI", 14, "bold"),
    bg=BG, fg="white"
)
score_label.pack(pady=10)

player_choice_label = tk.Label(
    root, text="👤 —",
    font=("Segoe UI", 16),
    bg=BG, fg="white"
)
player_choice_label.pack(pady=5)

computer_choice_label = tk.Label(
    root, text="🤖 ?",
    font=("Segoe UI", 16),
    bg=BG, fg="white"
)
computer_choice_label.pack(pady=5)

result_label = tk.Label(
    root, text="Press Start",
    font=("Segoe UI", 20, "bold"),
    bg=BG, fg=ACCENT
)
result_label.pack(pady=15)

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=15)

def move_button(text, emoji, color):
    return tk.Button(
        button_frame,
        text=f"{emoji} {text}",
        width=10,
        height=2,
        font=("Segoe UI", 12, "bold"),
        bg=color,
        fg="white",
        bd=0,
        command=lambda: player_move(text)
    )

move_button("Rock", "🪨", "#ef4444").grid(row=0, column=0, padx=6)
move_button("Paper", "📄", "#3b82f6").grid(row=0, column=1, padx=6)
move_button("Scissors", "✂️", "#22c55e").grid(row=0, column=2, padx=6)

start_btn = tk.Button(
    root,
    text="Start Game ▶",
    font=("Segoe UI", 12, "bold"),
    bg="#f59e0b",
    fg="black",
    width=18,
    height=2,
    bd=0,
    command=start_round
)
start_btn.pack(pady=25)

root.mainloop()
