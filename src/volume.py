import pyautogui
def increase_volume():
    pyautogui.press("volumeup")
    print("Volume increased")

def decrease_volume():
    pyautogui.press("volumedown")
    print("Volume decreased")

def mute_volume():
    pyautogui.press("volumemute")