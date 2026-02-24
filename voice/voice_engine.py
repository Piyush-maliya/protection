import speech_recognition as sr
import pyttsx3

# initialize speaker
engine = pyttsx3.init()

engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)


def speak(text):

    print(f"Agent: {text}")

    engine.say(text)
    engine.runAndWait()


def listen():

    try:
        recognizer = sr.Recognizer()

        with sr.Microphone() as source:

            print("Listening (Voice)...")

            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(source)

            text = recognizer.recognize_google(audio)

            print(f"User (Voice): {text}")

            return text

    except (sr.UnknownValueError, sr.RequestError, AttributeError, ImportError, Exception) as e:
        print(f"Voice input unavailable or failed: {e}")
        text = input("User (Text Input): ")
        if text.strip():
            return text
        return None
