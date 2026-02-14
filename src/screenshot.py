import os
import datetime
import mss
import mss.tools

def take_screenshot(save_dir="screenshots"):
    os.makedirs(save_dir, exist_ok=True)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = os.path.join(save_dir, f"screenshot_{timestamp}.png")

    with mss.mss() as sct:
        # Choose monitor safely
        monitor = sct.monitors[1] if len(sct.monitors) > 1 else sct.monitors[0]

        # Capture
        screenshot = sct.grab(monitor)

        # Save
        mss.tools.to_png(screenshot.rgb, screenshot.size, output=file_path)

    print(f"📸 Screenshot saved: {file_path}")
    return file_path
