
import pystray
from PIL import Image, ImageDraw


def create_icon():

    image = Image.new(
        "RGBA",
        (64, 64),
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(image)

    draw.polygon(
        [(32, 4), (10, 35), (54, 35)],
        fill="#38bdf8"
    )

    draw.ellipse(
        (10, 15, 54, 59),
        fill="#38bdf8"
    )

    return image


def create_tray(command_queue):

    def send_command(command):

        def action(icon, item):
            command_queue.put(command)

        return action

    menu = pystray.Menu(

        pystray.MenuItem(
            "Show reminder now",
            send_command("reminder")
        ),

        pystray.MenuItem(
            "Today's water intake",
            send_command("intake")
        ),

        pystray.MenuItem(
            "Settings",
            send_command("settings")
        ),

        pystray.Menu.SEPARATOR,

        pystray.MenuItem(
            "Pause reminders",
            send_command("pause")
        ),

        pystray.MenuItem(
            "Resume reminders",
            send_command("resume")
        ),

        pystray.Menu.SEPARATOR,

        pystray.MenuItem(
            "Exit Application",
            send_command("exit")
        )
    )

    return pystray.Icon(
        "HydroReminder",
        create_icon(),
        "HydroReminder",
        menu
    )
