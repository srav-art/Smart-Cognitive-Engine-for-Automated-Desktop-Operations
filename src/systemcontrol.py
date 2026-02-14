import os

def shutdown():
    os.system("shutdown /s /t 5")
    return "Shutting down in 5 seconds"

def restart():
    os.system("shutdown /r /t 5")
    return "Restarting in 5 seconds"

def lock_pc():
    os.system("rundll32.exe user32.dll,LockWorkStation")
    return "PC Locked"
