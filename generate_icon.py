
from tray import create_icon
from pathlib import Path

assets_dir = Path(__file__).resolve().parent / "assets"

assets_dir.mkdir(exist_ok=True)

icon = create_icon()

icon.save(
    assets_dir / "icon.ico",
    format="ICO",
    sizes=[(16, 16), (32, 32), (48, 48), (64, 64)]
)

print("Application icon created successfully!")
