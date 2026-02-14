import os
import webbrowser
import pyautogui
import time
import volume
import brightness
# -----------------------------
# Local App Commands
# -----------------------------
def open_app(app_path):
    try:
        os.startfile(app_path)
        print(f"Opening {app_path}...")
    except Exception as e:
        print(f"Error opening app: {e}")


