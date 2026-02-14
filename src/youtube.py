import pywhatkit
import webbrowser

def open_youtube():
    webbrowser.open("https://www.youtube.com")

def search_youtube(query):
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

def play_youtube(query):
    try:
        pywhatkit.playonyt(query)   # This will open and play the first result
        print(f"Playing on YouTube: {query}")
    except Exception as e:
        print(f"Error playing video: {e}")
