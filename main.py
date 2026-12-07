
import tkinter as tk
from tkinter import ttk, messagebox

import threading
import queue

from database import (
    initialize_database,
    add_water,
    get_today_total
)

from settings import load_settings
from settings_ui import open_settings
from tray import create_tray


initialize_database()

command_queue = queue.Queue()

paused = False
timer_id = None
active_popup = None
settings_window = None


def cancel_timer():

    global timer_id

    if timer_id is not None:
        root.after_cancel(timer_id)
        timer_id = None


def schedule_reminder(minutes=None):

    global timer_id

    cancel_timer()

    if paused:
        return

    if minutes is None:
        settings = load_settings()
        minutes = settings["reminder_interval"]

    timer_id = root.after(
        minutes * 60 * 1000,
        remind_water
    )


def close_popup():

    global active_popup

    if active_popup is not None:
        active_popup.destroy()
        active_popup = None


def exit_app():

    cancel_timer()
    tray_icon.stop()
    root.destroy()


def show_intake():

    settings = load_settings()
    total = get_today_total()
    goal = settings["daily_goal"]

    messagebox.showinfo(
        "Today's Water Intake",
        f"You have consumed {total} ml.\n"
        f"Daily goal: {goal} ml.",
        parent=root
    )


def show_settings():

    global settings_window

    if settings_window is not None:
        if settings_window.winfo_exists():
            settings_window.lift()
            settings_window.focus_force()
            return

    def settings_saved():

        global settings_window

        settings_window = None

        if active_popup is not None:
            close_popup()
            remind_water()
        else:
            schedule_reminder()

    parent = active_popup if active_popup else root

    settings_window = open_settings(
        parent,
        on_save=settings_saved
    )


def remind_water():

    global active_popup, timer_id

    cancel_timer()

    if active_popup is not None:
        active_popup.lift()
        active_popup.focus_force()
        return

    settings = load_settings()

    daily_goal = settings["daily_goal"]
    glass_amount = settings["glass_amount"]
    snooze_minutes = settings["snooze_interval"]

    popup = tk.Toplevel(root)
    active_popup = popup

    popup.title("HydroReminder")
    popup.geometry("420x540")
    popup.configure(bg="#0f172a")
    popup.resizable(False, False)
    popup.attributes("-topmost", True)

    total = get_today_total()
    percentage = int(total / daily_goal * 100)

    def dismiss():

        close_popup()
        schedule_reminder()

    def drink_water():

        add_water(glass_amount)

        print(
            "Today's total:",
            get_today_total(),
            "ml"
        )

        dismiss()

    def snooze():

        close_popup()
        schedule_reminder(snooze_minutes)

    def create_label(text, size, color, bold=False):

        font = (
            ("Segoe UI", size, "bold")
            if bold else ("Segoe UI", size)
        )

        tk.Label(
            popup,
            text=text,
            font=font,
            bg="#0f172a",
            fg=color
        ).pack(pady=5)

    def create_button(text, command, color):

        tk.Button(
            popup,
            text=text,
            command=command,
            bg=color,
            fg="white",
            font=("Segoe UI", 11),
            width=28,
            relief="flat",
            cursor="hand2"
        ).pack(pady=5)

    create_label("💧", 40, "#38bdf8")

    create_label(
        "Time to hydrate!",
        22,
        "white",
        True
    )

    create_label(
        "Take a break and drink water.",
        11,
        "#94a3b8"
    )

    create_label(
        "Today's water consumption",
        11,
        "#94a3b8"
    )

    create_label(
        f"{total} / {daily_goal} ml",
        24,
        "#38bdf8",
        True
    )

    ttk.Progressbar(
        popup,
        orient="horizontal",
        length=300,
        mode="determinate",
        maximum=daily_goal,
        value=min(total, daily_goal)
    ).pack(pady=10)

    create_label(
        f"{percentage}% of daily goal",
        10,
        "#94a3b8"
    )

    create_button(
        f"I've had water (+{glass_amount} ml)",
        drink_water,
        "#0284c7"
    )

    create_button(
        f"Snooze for {snooze_minutes} minute(s)",
        snooze,
        "#334155"
    )

    create_button(
        "Settings",
        show_settings,
        "#334155"
    )

    create_button(
        "Exit Application",
        exit_app,
        "#991b1b"
    )

    create_label(
        "Reminders paused" if paused else
        f"Reminder interval: "
        f"{settings['reminder_interval']} minute(s)",
        9,
        "#94a3b8"
    )

    popup.protocol(
        "WM_DELETE_WINDOW",
        dismiss
    )


def process_commands():

    global paused

    while True:

        try:
            command = command_queue.get_nowait()

        except queue.Empty:
            break

        if command == "reminder":

            remind_water()

        elif command == "intake":

            show_intake()

        elif command == "settings":

            show_settings()

        elif command == "pause":

            paused = True
            cancel_timer()

            print("Reminders paused.")

        elif command == "resume":

            paused = False

            if active_popup is None:
                schedule_reminder()

            print("Reminders resumed.")

        elif command == "exit":

            exit_app()
            return

    root.after(100, process_commands)


root = tk.Tk()
root.withdraw()
root.attributes("-topmost", True)

tray_icon = create_tray(command_queue)

tray_thread = threading.Thread(
    target=tray_icon.run,
    daemon=True
)

tray_thread.start()

print("HydroReminder is running!")

root.after(100, process_commands)

schedule_reminder()

root.mainloop()
