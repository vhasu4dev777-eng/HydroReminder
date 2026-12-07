
import tkinter as tk
from tkinter import messagebox
from settings import load_settings, save_settings


def open_settings(parent, on_save=None):

    settings = load_settings()

    window = tk.Toplevel(parent)
    window.title("HydroReminder - Settings")
    window.geometry("400x460")
    window.configure(bg="#0f172a")
    window.resizable(False, False)
    window.attributes("-topmost", True)

    tk.Label(
        window,
        text="Settings",
        font=("Segoe UI", 24, "bold"),
        bg="#0f172a",
        fg="#38bdf8"
    ).pack(pady=15)

    fields = {
        "reminder_interval": "Reminder interval (minutes)",
        "daily_goal": "Daily water goal (ml)",
        "glass_amount": "Glass amount (ml)",
        "snooze_interval": "Snooze duration (minutes)"
    }

    entries = {}

    for key, label in fields.items():

        tk.Label(
            window,
            text=label,
            font=("Segoe UI", 11),
            bg="#0f172a",
            fg="white"
        ).pack(pady=(8, 3))

        entry = tk.Entry(
            window,
            font=("Segoe UI", 12),
            bg="#1e293b",
            fg="white",
            insertbackground="white",
            justify="center",
            width=25
        )

        entry.insert(0, str(settings[key]))
        entry.pack(pady=5)

        entries[key] = entry

    def save():

        try:
            new_settings = {
                key: int(entry.get())
                for key, entry in entries.items()
            }

            if any(value <= 0 for value in new_settings.values()):
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter positive whole numbers.",
                parent=window
            )
            return

        try:
            save_settings(new_settings)

        except OSError as error:
            messagebox.showerror(
                "Save Failed",
                str(error),
                parent=window
            )
            return

        messagebox.showinfo(
            "Success",
            "Settings saved successfully!",
            parent=window
        )

        window.destroy()

        if on_save:
            on_save()

    tk.Button(
        window,
        text="Save Settings",
        command=save,
        bg="#0284c7",
        fg="white",
        font=("Segoe UI", 12),
        width=25,
        relief="flat",
        cursor="hand2"
    ).pack(pady=20)

    return window


if __name__ == "__main__":

    root = tk.Tk()
    root.withdraw()

    window = open_settings(root, on_save=root.destroy)
    window.protocol("WM_DELETE_WINDOW", root.destroy)

    root.mainloop()
