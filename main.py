import random
from datetime import datetime
from plyer import notification
import pyttsx3
import tkinter as tk
from tkinter import messagebox, ttk
import winsound

# TEXT TO SPEECH
engine = pyttsx3.init()

# Voice Speed
engine.setProperty('rate', 150)

# Female Voice
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# GLOBAL VARIABLES
water_count = 0
running = False
daily_goal = 8

# MOTIVATIONAL QUOTES
quotes = [
    "💧 Stay hydrated and stay healthy!",
    "🚰 Water is life. Drink more water!",
    "🌊 Keep your body refreshed!",
    "💪 Hydration boosts energy!",
    "✨ Drink water and feel fresh!",
    "🔥 Healthy habits build healthy lives!",
    "😊 Keep sipping water regularly!"
]

# START REMINDER
def start_reminder():
    global running

    if running:
        messagebox.showinfo(
            "Already Running",
            "Reminder is already running!"
        )
        return

    try:
        interval = int(interval_entry.get())

        if interval <= 0:
            raise ValueError

    except:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid minutes"
        )
        return

    running = True

    status_label.config(
        text="Status: Running ✅",
        fg="green"
    )

    reminder_loop(interval)

# STOP REMINDER
def stop_reminder():
    global running

    running = False

    status_label.config(
        text="Status: Stopped ❌",
        fg="red"
    )


# LIVE CLOCK
def update_clock():

    current = datetime.now().strftime("%I:%M:%S %p")

    clock_label.config(text=current)

    root.after(1000, update_clock)

# REMINDER LOOP
def reminder_loop(interval):

    if not running:
        return

    global water_count

    # Current Time
    current_time = datetime.now().strftime("%I:%M %p")

    # Random Quote
    quote = random.choice(quotes)

    # Windows Beep Sound
    winsound.Beep(1000, 500)

    # Desktop Notification
    notification.notify(
        title="💧 Drink Water Reminder",
        message=f"{quote}\n⏰ {current_time}",
        timeout=10
    )

    # Voice Reminder
    engine.say("Please drink water and stay hydrated")
    engine.runAndWait()

    # Increase Count
    water_count += 1

    # UPDATE LABELS
    count_label.config(
        text=f"Glasses Drank Today: {water_count}"
    )

    # Water Icons
    glass_label.config(
        text="💧 " * water_count
    )

    # Progress Percentage
    percentage = int((water_count / daily_goal) * 100)

    progress_label.config(
        text=f"Goal Completed: {percentage}%"
    )

    # Progress Bar
    progress["value"] = water_count

    # Goal Remaining
    if water_count >= daily_goal:

        goal_label.config(
            text="🎉 Daily Goal Completed!",
            fg="green"
        )

        engine.say("Congratulations! Daily goal completed")
        engine.runAndWait()

    else:

        goal_label.config(
            text=f"Goal Remaining: {daily_goal - water_count}",
            fg="#ff006e"
        )

    # Repeat Reminder
    root.after(
        interval * 60 * 1000,
        lambda: reminder_loop(interval)
    )

# MAIN WINDOW
root = tk.Tk()

root.title("💧 Smart Hydration Assistant")
root.geometry("520x650")
root.resizable(False, False)

# Background Color
root.config(bg="#1e1e2f")

# TITLE

title_label = tk.Label(
    root,
    text="💧 Smart Hydration Assistant",
    font=("Segoe UI", 24, "bold"),
    bg="#1e1e2f",
    fg="#4cc9f0"
)

title_label.pack(pady=20)


# CLOCK
clock_label = tk.Label(
    root,
    font=("Segoe UI", 18, "bold"),
    bg="#1e1e2f",
    fg="white"
)

clock_label.pack(pady=5)

update_clock()


# INPUT LABEL
interval_text = tk.Label(
    root,
    text="Enter Reminder Time (Minutes)",
    font=("Segoe UI", 14),
    bg="#1e1e2f",
    fg="white"
)

interval_text.pack(pady=10)

# ENTRY BOX
interval_entry = tk.Entry(
    root,
    font=("Segoe UI", 16),
    justify="center",
    width=10,
    bd=3
)

interval_entry.pack(pady=10)

interval_entry.insert(0, "1")

# BUTTON FRAME
button_frame = tk.Frame(
    root,
    bg="#1e1e2f"
)

button_frame.pack(pady=20)


# START BUTTON
start_button = tk.Button(
    button_frame,
    text="▶ Start",
    font=("Segoe UI", 14, "bold"),
    bg="#06d6a0",
    fg="white",
    width=12,
    bd=0,
    pady=8,
    command=start_reminder
)

start_button.grid(row=0, column=0, padx=15)

# STOP BUTTON
stop_button = tk.Button(
    button_frame,
    text="⏹ Stop",
    font=("Segoe UI", 14, "bold"),
    bg="#ef476f",
    fg="white",
    width=12,
    bd=0,
    pady=8,
    command=stop_reminder
)

stop_button.grid(row=0, column=1, padx=15)

# STATUS LABEL
status_label = tk.Label(
    root,
    text="Status: Waiting ⌛",
    font=("Segoe UI", 14, "bold"),
    bg="#1e1e2f",
    fg="yellow"
)

status_label.pack(pady=10)

# WATER COUNT
count_label = tk.Label(
    root,
    text="Glasses Drank Today: 0",
    font=("Segoe UI", 18, "bold"),
    bg="#1e1e2f",
    fg="#4cc9f0"
)

count_label.pack(pady=15)

# WATER ICONS
glass_label = tk.Label(
    root,
    text="",
    font=("Segoe UI Emoji", 20),
    bg="#1e1e2f",
    fg="white"
)

glass_label.pack(pady=5)

# GOAL LABEL
goal_label = tk.Label(
    root,
    text="Goal Remaining: 8",
    font=("Segoe UI", 16, "bold"),
    bg="#1e1e2f",
    fg="#ff006e"
)

goal_label.pack(pady=10)

# PROGRESS LABEL
progress_label = tk.Label(
    root,
    text="Goal Completed: 0%",
    font=("Segoe UI", 14, "bold"),
    bg="#1e1e2f",
    fg="white"
)

progress_label.pack(pady=10)

# PROGRESS BAR

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=300,
    mode="determinate",
    maximum=daily_goal
)

progress.pack(pady=15)

# FOOTER
footer = tk.Label(
    root,
    text="Made with Python ❤️",
    font=("Segoe UI", 10),
    bg="#1e1e2f",
    fg="gray"
)

footer.pack(side="bottom", pady=20)

# RUN APPLICATION
root.mainloop()
