from flask import Flask, request, jsonify
import speech_recognition as sr
import pyttsx3
import base64
import io
import sys
import webbrowser

# 1. Add old modules path
sys.path.append("../src")

import youtube
import google
import whatsapp
import calculator
import brightness
import volume

app = Flask(__name__)
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.save_to_file(text, "response.wav")
    engine.runAndWait()
    with open("response.wav", "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


# 2. COMMAND HANDLER
def handle_command(command):

    command = command.lower()

    # OPEN YOUTUBE
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com/")
        return "Opening YouTube"

    # SEARCH ON YOUTUBE
    elif "search youtube for" in command:
        query = command.replace("search youtube for", "").strip()
        youtube.search(query)
        return f"Searching YouTube for {query}"

    # GOOGLE SEARCH
    elif "search google for" in command:
        query = command.replace("search google for", "").strip()
        google.search(query)
        return f"Searching Google for {query}"

    # WHATSAPP MESSAGE
    elif "send whatsapp to" in command:
        whatsapp.send_message_from_voice(command)
        return "Sending WhatsApp message"

    # CALCULATE
    elif "calculate" in command:
        result = calculator.calculate_from_voice(command)
        return f"Result is {result}"

    # VOLUME CONTROL
    elif "increase volume" in command:
        volume.increase()
        return "Increasing volume"

    elif "decrease volume" in command:
        volume.decrease()
        return "Decreasing volume"

    # BRIGHTNESS CONTROL
    elif "increase brightness" in command:
        brightness.increase()
        return "Increasing brightness"

    elif "decrease brightness" in command:
        brightness.decrease()
        return "Decreasing brightness"

    # DEFAULT
    return "Command recognized but no action defined."


@app.route("/listen", methods=["POST"])
def listen():
    try:
        audio_file = request.files["audio"]
        audio_bytes = audio_file.read()

        audio_data = sr.AudioFile(io.BytesIO(audio_bytes))
        with audio_data as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)
        print("User said:", text)

        # 3. Execute command
        action_reply = handle_command(text)

        # 4. Speak response
        response_audio = speak(action_reply)

        return jsonify({"text": text, "reply": action_reply, "audio": response_audio})

    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(debug=True)
