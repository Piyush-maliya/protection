from voice.voice_engine import speak, listen
from core.enforcement_engine import engine

def main():

    speak("ClawGuard X is ready")

    while True:

        command = listen()

        if command is None:
            continue

        if command.lower() == "exit":

            speak("Goodbye")

            break

        result = engine.handle(command)

        speak(str(result))


if __name__ == "__main__":
    main()