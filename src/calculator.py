import pyautogui
import time
import re
import os

def open_calculator():
    pyautogui.press("win")
    time.sleep(1)
    pyautogui.write("calculator")
    pyautogui.press("enter")
    time.sleep(2)

def calculate(expression):
    try:
        # Normalize spoken input
        expr = expression.lower()
        expr = expr.replace("plus", "+").replace("add", "+")
        expr = expr.replace("minus", "-").replace("subtract", "-")
        expr = expr.replace("into", "*").replace("times", "*").replace("multiply", "*")
        expr = expr.replace("divide", "/").replace("by", "/")

        # Remove filler words
        expr = expr.replace("calculate", "").replace("what is", "").strip()

        # Clean up invalid characters (only allow digits, operators, parentheses, space)
        expr = re.sub(r"[^0-9\+\-\*\/\(\)\.\s]", "", expr)

        # Safely evaluate in Python
        result = eval(expr)

        # --- Type into Calculator ---
        # Calculator understands * and / when typed
        pyautogui.write(expr)
        pyautogui.press("enter")

        return result
    except Exception as e:
        return f"Error: {str(e)}"

def close_calculator(delay=10):
    """
    Closes the Calculator app after a delay.
    :param delay: seconds to wait before closing
    """
    try:
        print(f"Closing Calculator in {delay} seconds...")
        time.sleep(delay)
        os.system("taskkill /f /im ApplicationFrameHost.exe")
        print("Calculator closed")
    except Exception as e:
        print(f"Error closing calculator: {e}")
