import speech_recognition as sr
import pyttsx3
import time
import gmail
import voice_commands  # updated module with WhatsApp, Calculator, etc.
import volume
import brightness
import youtube
import compiler
import calculator
import whatsapp
import google
from screenshot import take_screenshot
from applauncher import open_app
from systemcontrol import shutdown
from notes import take_note, read_notes
from weather import get_weather
from fun import tell_joke
import webbrowser
import pyautogui

# -----------------------------
# Initialize TTS
# -----------------------------
engine = pyttsx3.init()

# -----------------------------
# Voice command function
# -----------------------------
def take_command(prompt=None):
    r = sr.Recognizer()
    if prompt:
        engine.say(prompt)
        engine.runAndWait()
        time.sleep(0.2)
    try:
        with sr.Microphone() as source:
            print("🎙 Listening...")
            r.pause_threshold = 1
            audio = r.listen(source)
    except OSError:
        print("Microphone not found! Please type your command.")
        return input("Enter command: ").lower()
    try:
        print("🔍 Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""
    except sr.RequestError:
        print("Could not request results due to network issue")
        return ""

# -----------------------------
# Main Assistant Loop
# -----------------------------
def main():
    engine.say("Hello! I am your voice assistant. How can I help you?")
    engine.runAndWait()

    while True:
        query = take_command()

        if not query:
            continue

        # -----------------------------
        # Website Commands
        # -----------------------------
        if "open youtube" in query:
            youtube.open_youtube()
            engine.say("Opening YouTube")
            engine.runAndWait()

        elif "search youtube" in query:
            search_query = take_command("What should I search on YouTube?")
            if search_query:
                youtube.search_youtube(search_query)
                engine.say(f"Searching YouTube for {search_query}")
                engine.runAndWait()

        elif "play" in query and "youtube" in query:
            video_query = query.replace("play", "").replace("on youtube", "").strip()
            if not video_query:
                video_query = take_command("What should I play on YouTube?")
            if video_query:
                youtube.play_youtube(video_query)
                engine.say(f"Playing {video_query} on YouTube")
                engine.runAndWait()

        elif "open google" in query:
            google.open_google()
            engine.say("Opening Google")
            engine.runAndWait()

        elif "search google" in query:
            search_query = take_command("What should I search on Google?")
            if search_query:
                google.search_google(search_query)
                engine.say(f"Searching Google for {search_query}")
                engine.runAndWait()

        # -----------------------------
        # Local App Commands
        # -----------------------------
        elif "open calculator" in query:
            calculator.open_calculator()
            engine.say("Calculator opened. What do you want me to calculate?")
            engine.runAndWait()
            calc_query = take_command()
            if calc_query:
                result = calculator.calculate(calc_query)
                engine.say(f"The result is {result}")
                engine.runAndWait()
                calculator.close_calculator()
                engine.say("Calculator closed")
                engine.runAndWait()

        elif "close calculator" in query:
            calculator.close_calculator(delay=5)
            engine.say("Calculator will be closed shortly")
            engine.runAndWait()

        # -----------------------------
        # WhatsApp Commands
        # -----------------------------
        elif "open whatsapp" in query:
            whatsapp.open_whatsapp()
            engine.say("WhatsApp opened")
            engine.runAndWait()

        elif "send whatsapp" in query:
            contact = ""
            message = ""
            for _ in range(3):
                engine.say("Which contact do you want to send the message to?")
                engine.runAndWait()
                contact = take_command()
                if contact:
                    break
            else:
                contact = input("Type contact name: ")

            for _ in range(3):
                engine.say(f"What message should I send to {contact}?")
                engine.runAndWait()
                message = take_command()
                if message:
                    break
            else:
                message = input("Type message: ")

            if contact and message:
                whatsapp.send_whatsapp_message(contact, message)
                engine.say(f"Message sent to {contact}")
                engine.runAndWait()
            else:
                engine.say("Failed to get contact or message")
                engine.runAndWait()

        # -----------------------------
        # Gmail Commands
        # -----------------------------
        elif "open gmail" in query:
            engine.say("Opening Gmail")
            engine.runAndWait()
            gmail.open_gmail()

        elif "compose email" in query:
            #to = take_command("Please say the recipient's email address")
            webbrowser.open("https://mail.google.com/mail/u/0/#inbox?compose=new")
            if not to:
                engine.say("No recipient detected. Try again later.")
                engine.runAndWait()
                continue

            subject = take_command("Please say the subject") or ""
            body = take_command("Please dictate the message") or ""

            gmail.compose_email()
            gmail.type_email(to, subject, body)
            gmail.send_email()
            engine.say("Your email has been sent successfully.")
            engine.runAndWait()

        # -----------------------------
        # System Controls: Volume, Brightness, Shutdown
        # -----------------------------
        elif "increase volume" in query:
            volume.increase_volume()
            engine.say("Volume increased")
            engine.runAndWait()
        elif "decrease volume" in query:
            volume.decrease_volume()
            engine.say("Volume decreased")
            engine.runAndWait()
        elif "mute volume" in query:
            volume.mute_volume()
            engine.say("Volume muted")
            engine.runAndWait()
        elif "increase brightness" in query:
            brightness.increase_brightness()
            engine.say("Brightness increased")
            engine.runAndWait()
        elif "decrease brightness" in query:
            brightness.decrease_brightness()
            engine.say("Brightness decreased")
            engine.runAndWait()
        elif "shutdown" in query:
            shutdown()
            engine.say("Shutting down the system")
            engine.runAndWait()

        # -----------------------------
        # Compiler Commands
        # -----------------------------
        elif "open compiler" in query:
            language = take_command("Which language compiler should I open? Python, C, C++, or Java?")
            if language and compiler.open_compiler(language):
                engine.say(f"Opening {language} compiler")
                engine.runAndWait()
            else:
                engine.say("Sorry, I don't support that language yet")
                engine.runAndWait()

        # -----------------------------
        # Miscellaneous Commands
        # -----------------------------
        elif "screenshot" in query or "take screenshot" in query:
            take_screenshot()
            engine.say("Screenshot captured and saved.")
            engine.runAndWait()

        elif "note" in query:
            note_text = take_command("What should I write in your note?")
            take_note(note_text)
            engine.say("Note saved successfully")
            engine.runAndWait()

        elif "weather" in query:
            city = take_command("Which city's weather should I fetch?")
            weather_info = get_weather(city)
            engine.say(weather_info)
            engine.runAndWait()

        elif "joke" in query:
            joke = tell_joke()
            engine.say(joke)
            engine.runAndWait()

        elif "open" in query:
            app_name = query.replace("open ", "")
            open_app(app_name)
            engine.say(f"Opening {app_name}")
            engine.runAndWait()

        # -----------------------------
        # Exit
        # -----------------------------
        elif "exit" in query or "quit" in query:
            engine.say("Goodbye!")
            engine.runAndWait()
            break

        # -----------------------------
        # Catch-all
        # -----------------------------
        else:
            engine.say("I did not understand that command. Please try again.")
            engine.runAndWait()


if __name__ == "__main__":
    main()
