import os
import sys
import threading
import time
import json
import tkinter as tk
from tkinter import *
from tkinter import messagebox
from pathlib import Path
from pynput.mouse import Button as MouseButton, Controller, Listener

# AutoClicker Script
# v1.0.0

version = "v1.0.0"


def submit(
    mouseButton: tk.StringVar,
    clickDuty: Entry,
    clicksPerSecond: Entry,
) -> None:
    """
    Get the submitted values for the auto-clicker configuration from the user.

    Args:
        mouseButton (tk.StringVar): The selected mouse button ('left', 'right', or 'middle').
        clickDuty (Entry): The duty cycle percentage (1-99%) determining how long the click is held.
        clicksPerSecond (Entry): The target number of clicks per second (CPS).
    """
    global mouse_button, duty_cycle, clicks_per_second, hold_button

    try:
        mouse_button = str(mouseButton.get()).strip().lower()
        duty_cycle = float(clickDuty.get())
        clicks_per_second = float(clicksPerSecond.get())

        if mouse_button not in ("left", "right", "middle"):
            messagebox.showerror("Invalid Settings", "Mouse button must be 'left', 'right', or 'middle'.")
            return
        elif not (0 < duty_cycle < 100):
            messagebox.showerror("Invalid Settings", "Click duty must be between 0 and 100 (exclusive).")
            return
        elif clicks_per_second <= 0:
            messagebox.showerror("Invalid Settings", "Clicks per second must be greater than 0.")
            return

    except ValueError:
        messagebox.showerror("Invalid Settings", "Click duty and clicks per second must be valid numbers.")
        return
    except Exception as e:
        messagebox.showerror("Invalid Settings", f"Invalid input entered: {e}")
        return

    config["mouse_button"] = mouse_button
    config["duty_cycle"] = duty_cycle
    config["clicks_per_second"] = clicks_per_second
    save_config(config)

    for widget in window.winfo_children():
        widget.destroy()

    # Resize to a compact status window
    window.geometry("420x260")
    Label(window, font=("Arial", 20, "bold"), text="Currently Auto Clicking...").pack(pady=(25, 8))
    Label(
        window, 
        font=("Arial", 13), 
        text=f"Button: {mouse_button.capitalize()} | CPS: {clicks_per_second} | Duty: {duty_cycle}%"
    ).pack(pady=(0, 20))

    Button(window, font=("Arial", 15), text="Stop & Quit", width=18, command=on_close).pack(pady=5)

    button_map = {
        "left": MouseButton.left, 
        "right": MouseButton.right, 
        "middle": MouseButton.middle
    }
    mouse_button = button_map[mouse_button]
    hold_button = mouse_button

    threading.Thread(target=click_loop, daemon=True).start()
    listener = Listener(on_click=on_click)
    listener.daemon = True
    listener.start()


    
def on_close() -> None:
    """
    Completely quit and destroy the window, exiting the script.
    """
    window.quit()
    window.destroy()
    sys.exit(0)
    

def setting_configuration() -> None:
    """
    Configures and displays the audio detection settings.
    """
    window.grid_columnconfigure((0, 1), weight=1)
    
    title_label = Label(window, font=("Arial", 25), text="Enter your settings in the boxes below")
    title_label.grid(row=0, column=0, columnspan=2, pady=20)
    
    
    def add_field(
        text: str, 
        row: int, 
        default_val: int | float | str, 
        ) -> Entry:
        """
        Create a labeled Entry field in the settings grid.
        
        Args:
            text (str): The label text beside the input box.
            row (int): The grid row index where the label and input box are placed.
            default_val (int | float | str): The initial value pre-filled inside the input box.

        Returns:
            Entry: The main Tkinter Entry object.
        """
        label = Label(window, font=("Arial", 20), text=text)
        label.grid(row=row, column=0, sticky="e", padx=10, pady=8)
        
        entry = Entry(window, font=("Arial", 18), bg="White", fg="Black", insertbackground="Black")
        entry.insert(0, str(default_val))
        entry.grid(row=row, column=1, sticky="w", padx=10, pady=8)
        return entry

    mouse_button = add_field("Mouse Button: ", 1, config["mouse_button"])
    clicks_per_second = add_field("Clicks Per Second: ", 2, config["clicks_per_second"])
    duty_cycle = add_field("Click Duty (%): ", 3, config["duty_cycle"])

    submitButton = Button(
        window,
        font=("Arial", 16),
        text="Submit",
        command=lambda: submit(mouse_button, duty_cycle, clicks_per_second),
    )

    submitButton.grid(row=10, column=0, columnspan=2, pady=20)
    

def get_file_path(filename: str) -> Path:
    """
    Resolve the external file(s) beside the script or executable.
    """
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).resolve().parent / filename
    return Path(__file__).resolve().parent.parent / filename


def load_config() -> dict:
    """
    Loads the configuration from CONFIG_FILE, creating it with default values if missing.

    Returns:
        dict: The loaded configuration dictionary merged with DEFAULT_CONFIG.
    """
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_CONFIG, f, indent=4)
        return DEFAULT_CONFIG.copy()
    
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        saved = json.load(f)
        return {**DEFAULT_CONFIG, **saved}


def save_config(cfg: dict) -> None:
    """
    Saves the given configuration dictionary to CONFIG_FILE as formatted JSON.

    Args:
        cfg (dict): The configuration dictionary to save.
    """
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=4)

button_types = {
    "1": MouseButton.left,
    "2": MouseButton.right,
    "3": MouseButton.middle,
}

mouse = Controller()
button_held = False
mouse_button = None
clicks_per_second = 0
duty_cycle = 0
is_clicking = False

CONFIG_FILE = get_file_path("config.json")
DEFAULT_CONFIG = {  # config.json
    "mouse_button": "right",
    "clicks_per_second": 0,
    "duty_cycle": 0
}

config = load_config()
mouse_button = config["mouse_button"]
clicks_per_second = config["clicks_per_second"]
duty_cycle = config["duty_cycle"]

config["mouse_button"] = mouse_button
config["clicks_per_second"] = clicks_per_second
config["duty_cycle"] = duty_cycle


def click_loop():
    global is_clicking
    interval = 1 / clicks_per_second
    hold_time = interval * (duty_cycle / 100)
    release_time = interval - hold_time

    while True:
        if button_held:
            is_clicking = True
            mouse.press(mouse_button)
            time.sleep(hold_time)
            mouse.release(mouse_button)
            is_clicking = False
            time.sleep(release_time)
        else:
            time.sleep(0.01)


def on_click(_x, _y, button, pressed):
    global button_held, hold_button
    if is_clicking:
        return
    if button == hold_button:
        button_held = pressed
    
    
def main() -> None:  # Initilization
    """
    Initialize the environment, configure the GUI window, and start the main event loop.
    """
    global window, mouse_button, clicks_per_second, duty_cycle, is_clicking

    window = tk.Tk()
    window.withdraw()

    width = 800
    height = 400
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))
    window.title(f"Auto Clicker {version}")
    window.geometry(f"{width}x{height}+{x}+{y}")

    # Exit the entire script if the user clicks the window's 'X' button
    window.protocol("WM_DELETE_WINDOW", on_close)

    setting_configuration()
    window.deiconify()
    window.mainloop()
    
    threading.Thread(target=click_loop, daemon=True).start()
    with Listener(on_click=on_click) as listener:
        listener.join()

if __name__ == "__main__":
    main()
