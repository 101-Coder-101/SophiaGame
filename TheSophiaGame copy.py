import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import random

try:
    import winsound
except ImportError:
    winsound = None


# --- Splash Screen ---
def show_splash(next_function):
    splash = tk.Toplevel()
    splash.overrideredirect(True)  # remove title bar
    splash.geometry("450x200+600+300")  # size + position
    splash.configure(bg="black")

    title = tk.Label(splash, text="Loading CoolGame…", font=("Arial", 16, "bold"), fg="lime", bg="black")
    title.pack(pady=10)

    progress = ttk.Progressbar(splash, length=350, mode="determinate")
    progress.pack(pady=10)

    tip_label = tk.Label(splash, text="", font=("Arial", 10), fg="white", bg="black")
    tip_label.pack(pady=5)

    tips = [
        "Optimizing potato graphics…",
        "Downloading RAM…",
        "Stealing your cookies… 🍪",
        "Connecting to NASA servers…",
        "Spawning creepers… 💣",
        "Warming up hamsters on the wheel… 🐹",
        "Charging flux capacitor… ⚡",
        "Contacting aliens… 👽",
        "Installing malware (just kidding)…",
        "Polishing pixels… ✨"
    ]

    def fake_load():
        for i in range(101):
            time.sleep(0.05)
            progress["value"] = i
            if i % 10 == 0:
                tip_label.config(text=random.choice(tips))
            splash.update_idletasks()

        splash.destroy()
        next_function()

    threading.Thread(target=fake_load).start()


# --- Prank White Screen with Countdown ---
def prank_white_screen():
    white = tk.Toplevel()
    white.attributes("-fullscreen", True)
    white.configure(bg="white")
    white.attributes("-topmost", True)
    white.bind("<Escape>", lambda e: white.destroy())

    countdown_label = tk.Label(white, text="", font=("Arial", 100, "bold"), bg="white", fg="black")
    countdown_label.pack(expand=True)

    start_time = time.time()

    def show_fake_error():
        # After 1 minute, show fake error
        messagebox.showerror("CoolGame Error", "Game crashed: please restart.")
        # Then prank message
        messagebox.showinfo("Prank", "Haha just a prank! 😆\nBut you’re still stuck in a white screen!")

    def update_countdown():
        elapsed = time.time() - start_time
        if elapsed >= 60:
            show_fake_error()
            start_time2 = time.time()  # restart loop
            return

        remaining = 10 - int(elapsed % 10)

        if remaining <= 3:
            countdown_label.config(fg="red")
            if winsound:
                threading.Thread(target=lambda: winsound.Beep(1000, 300)).start()
        else:
            countdown_label.config(fg="black")

        countdown_label.config(text=str(remaining))
        white.after(1000, update_countdown)

    update_countdown()


# --- Main Launcher ---
def start_prank():
    root = tk.Tk()
    root.withdraw()  # hide main root window
    show_splash(prank_white_screen)
    root.mainloop()


if __name__ == "__main__":
    start_prank()
