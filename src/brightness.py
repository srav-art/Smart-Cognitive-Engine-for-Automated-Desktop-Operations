import screen_brightness_control as sbc

def increase_brightness():
    try:
        current = sbc.get_brightness(display=0)[0]  # get current brightness
        new_level = min(current + 10, 100)          # increase by 10, max 100
        sbc.set_brightness(new_level, display=0)
        print(f"Brightness increased to {new_level}%")
    except Exception as e:
        print(f"Error increasing brightness: {e}")

def decrease_brightness():
    try:
        current = sbc.get_brightness(display=0)[0]  # get current brightness
        new_level = max(current - 10, 0)            # decrease by 10, min 0
        sbc.set_brightness(new_level, display=0)
        print(f"Brightness decreased to {new_level}%")
    except Exception as e:
        print(f"Error decreasing brightness: {e}")
