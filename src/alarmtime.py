import time
import datetime
import playsound

def set_alarm(alarm_time, sound_file="alarm.mp3"):
    print(f"Alarm set for {alarm_time}")
    while True:
        now = datetime.datetime.now().strftime("%H:%M")
        if now == alarm_time:
            playsound.playsound(sound_file)
            return "Wake up! Alarm ringing!"
        time.sleep(30)

def set_timer(seconds, sound_file="alarm.mp3"):
    time.sleep(seconds)
    playsound.playsound(sound_file)
    return "Timer ended!"
