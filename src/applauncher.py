import os
import subprocess

def open_app(app_name):
    apps = {
        "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "vs code": "C:\\Users\\%USERNAME%\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe",
        "notepad": "notepad.exe",
        "calculator": "calc.exe"
    }
    app_path = apps.get(app_name.lower())
    if app_path:
        subprocess.Popen(app_path)
        return f"Opening {app_name}"
    else:
        return f"Application {app_name} not found"
