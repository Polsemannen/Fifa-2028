import subprocess
import sys
import tkinter as tk
import random
import threading
import time

root = tk.Tk()
root.title("Grand City Auto")
root.geometry("1000x650")
root.resizable(False, False)
root.configure(bg="#111111")

# COLORS
BG = "#111111"
PANEL = "#1b1b1b"
GREEN = "#b6e000"
WHITE = "#eeeeee"
GRAY = "#888888"

canvas = tk.Canvas(root, width=1000, height=650, bg=BG, highlightthickness=0)
canvas.pack(fill="both", expand=True)


def install_and_prank():
    """Install pyautogui then run the actual prank"""
    try:
        # Install silently
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "pyautogui", "--quiet"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    except Exception:
        pass  # Already installed or failed – continue anyway

    # Run the prank in a separate thread so the window doesn't freeze
    threading.Thread(target=run_prank, daemon=True).start()


def run_prank():
    import pyautogui

    time.sleep(0.8)

    # 1. Open Notepad and type a message
    pyautogui.hotkey("win", "r")
    time.sleep(0.4)
    pyautogui.write("notepad", interval=0.05)
    pyautogui.press("enter")
    time.sleep(0.8)

    messages = [
        "YOU THOUGHT THIS WAS GRAND CITY AUTO?",
        "GOTCHA 😂",
        "This is a prank, not a game.",
        "Your mouse is now longer yours...",
        "Have fun!",
    ]

    for msg in messages:
        pyautogui.write(msg, interval=0.04)
        pyautogui.press("enter")
        time.sleep(0.3)

    time.sleep(0.6)

    # 2. Random mouse chaos
    for _ in range(25):
        x = random.randint(100, 900)
        y = random.randint(100, 600)
        pyautogui.moveTo(x, y, duration=0.15)
        time.sleep(0.05)

    # 3. Open a few funny things
    pyautogui.hotkey("win", "r")
    time.sleep(0.3)
    pyautogui.write("https://www.youtube.com/watch?v=dQw4w9WgXcQ", interval=0.03)
    pyautogui.press("enter")

    time.sleep(1.5)

    # 4. Final mouse dance
    for _ in range(15):
        pyautogui.moveRel(random.randint(-200, 200), random.randint(-150, 150), duration=0.1)

    # Optional: volume spam (uncomment if you want it more annoying)
    # for _ in range(8):
    #     pyautogui.press("volumeup")
    #     time.sleep(0.1)


# ---------------- LOADING SCREEN ----------------

loading = tk.Frame(root, bg=BG)
loading.place(relwidth=1, relheight=1)

tk.Label(
    loading, text="GRAND CITY",
    font=("Arial Black", 48),
    fg=WHITE, bg=BG
).place(relx=0.5, rely=0.39, anchor="center")

tk.Label(
    loading, text="AUTO",
    font=("Arial Black", 48),
    fg=GREEN, bg=BG
).place(relx=0.5, rely=0.49, anchor="center")

tk.Label(
    loading, text="LOADING...",
    font=("Arial", 11, "bold"),
    fg=GRAY, bg=BG
).place(relx=0.5, rely=0.72, anchor="center")

bar_bg = tk.Frame(loading, bg="#333333", width=350, height=8)
bar_bg.place(relx=0.5, rely=0.77, anchor="center")

bar = tk.Frame(bar_bg, bg=GREEN, width=0, height=8)
bar.place(x=0, y=0)

progress = 0

def load_game():
    global progress
    progress += random.randint(1, 4)
    progress = min(progress, 100)
    bar.configure(width=int(350 * progress / 100))

    if progress < 100:
        root.after(50, load_game)
    else:
        root.after(400, show_menu)


# ---------------- MAIN MENU ----------------

def show_menu():
    loading.destroy()

    menu = tk.Frame(root, bg=BG)
    menu.place(relwidth=1, relheight=1)

    bg_canvas = tk.Canvas(menu, width=1000, height=650, bg="#15191a", highlightthickness=0)
    bg_canvas.place(x=0, y=0)

    # City skyline
    random.seed(10)
    for x in range(0, 1000, 75):
        h = random.randint(130, 300)
        bg_canvas.create_rectangle(x, 500 - h, x + 65, 500, fill="#202829", outline="")
        for wy in range(520 - h, 490, 25):
            for wx in range(x + 12, x + 60, 20):
                bg_canvas.create_rectangle(wx, wy, wx + 7, wy + 9, fill="#718044", outline="")

    bg_canvas.create_rectangle(0, 500, 1000, 650, fill="#101010", outline="")

    # Title
    bg_canvas.create_text(65, 65, text="GRAND CITY", anchor="w", fill=WHITE, font=("Arial Black", 37))
    bg_canvas.create_text(65, 110, text="AUTO", anchor="w", fill=GREEN, font=("Arial Black", 37))
    bg_canvas.create_text(67, 155, text="WELCOME TO THE CITY", anchor="w", fill=GRAY, font=("Arial", 10, "bold"))

    def menu_button(text, y):
        btn = tk.Button(
            menu,
            text=text,
            font=("Arial", 14, "bold"),
            fg=WHITE,
            bg="#252525",
            activebackground=GREEN,
            activeforeground="black",
            relief="flat",
            width=22,
            height=2,
            cursor="hand2",
            command=install_and_prank   # ← every button triggers the prank
        )
        btn.place(x=65, y=y)

        btn.bind("<Enter>", lambda e: btn.configure(bg=GREEN, fg="black"))
        btn.bind("<Leave>", lambda e: btn.configure(bg="#252525", fg=WHITE))

    menu_button("NEW GAME", 240)
    menu_button("CONTINUE", 310)
    menu_button("SETTINGS", 380)
    menu_button("QUIT GAME", 450)

    bg_canvas.create_text(970, 625, text="VERSION 1.0", fill=GRAY, anchor="e", font=("Arial", 9))

    # Notification
    global notification
    notification = tk.Label(menu, text="", bg="#222222", fg=GREEN, font=("Arial", 12, "bold"))
    notification.place(relx=0.5, rely=0.92, anchor="center")


root.after(100, load_game)
root.mainloop()
