# gmail.py
import webbrowser
import pyautogui
import time

# -----------------------------
# Open Gmail in default browser
# -----------------------------
def open_gmail():
    webbrowser.open("https://mail.google.com/")
    time.sleep(5)  # wait for Gmail to load

# -----------------------------
# Compose a new email
# -----------------------------
def compose_email():
    # Try to click 'Compose' button image if exists
    # Replace 'compose.png' with a screenshot of your Compose button
    compose_button_pos = pyautogui.locateCenterOnScreen('compose.png', confidence=0.8)
    if compose_button_pos:
        pyautogui.click(compose_button_pos)
    else:
        # Fallback: press 'c' to compose in Gmail
        pyautogui.press('c')
    time.sleep(2)

# -----------------------------
# Type recipient, subject, and body
# -----------------------------
def type_email(to, subject, body):
    time.sleep(1)
    # Type recipient
    pyautogui.write(to)
    pyautogui.press('tab')  # move to subject
    time.sleep(0.5)

    # Type subject
    pyautogui.write(subject)
    pyautogui.press('tab')  # move to message body
    time.sleep(0.5)

    # Type message body
    pyautogui.write(body)
    time.sleep(0.5)

# -----------------------------
# Send email
# -----------------------------
def send_email():
    pyautogui.hotkey('ctrl', 'enter')
    time.sleep(2)
