import pyautogui
import time
def open_whatsapp():
    try:
        # Open Start menu and search WhatsApp
        pyautogui.press("win")
        time.sleep(1)
        pyautogui.write("WhatsApp")
        time.sleep(1)
        pyautogui.press("enter")
        time.sleep(3)  # wait for WhatsApp to open
        print("WhatsApp opened")
    except Exception as e:
        print(f"Error opening WhatsApp: {e}")

def send_whatsapp_message(contact, message):
    try:
        # Focus on WhatsApp search bar
        pyautogui.hotkey('ctrl', 'f')
        time.sleep(1)
        pyautogui.write(contact)
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(0.5)

        # Type and send the message
        pyautogui.write(message)
        pyautogui.press('enter')
        print(f"Message sent to {contact}")
    except Exception as e:
        print(f"Error sending WhatsApp message: {e}")
