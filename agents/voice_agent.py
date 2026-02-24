import pyttsx3
import speech_recognition as sr


class VoiceAgent:

    def __init__(self):

        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 170)

        self.recognizer = sr.Recognizer()


    # SPEAK
    def speak(self, text):

        print(f"[VOICE] {text}")
        self.engine.say(text)
        self.engine.runAndWait()


    # LISTEN
    def listen(self):

        with sr.Microphone() as source:

            print("[VOICE] Listening...")

            self.recognizer.adjust_for_ambient_noise(source)

            audio = self.recognizer.listen(source)

        try:

            text = self.recognizer.recognize_google(audio)

            print(f"[VOICE INPUT] {text}")

            return text.lower()

        except:

            return None


voice_agent = VoiceAgent()