# Speech recognition program with python
import webbrowser
import speech_recognition as sr

# Create an instance of the recognizer
r = sr.Recognizer()

# Keyword you can use to trigger the speech recognition
keyword = "hello"

def recognize_speech():
    with sr.Microphone() as source:
        print("listening for a keyword:...")
        # Adjust for ambient noise to improve accuracy
        r.adjust_for_ambient_noise(source)
        # Listen to the audio from the microphone
        audio = r.listen(source)

    text = ""  # Initialize text variable outside the try block

    try:
        # Try to use Google's Web Speech API first
        text = r.recognize_google(audio).lower()
        print("Using Google's Web Speech API")
        print("You said: " + text)

    except sr.RequestError:
        # If Google's API is not available, use PocketSphinx as a fallback
        print("Google API unavailable, using PocketSphinx...")
        try:
            text = r.recognize_sphinx(audio).lower()
            print("Using offline PocketSphinx engine")
            print("You said: " + text)
        except sr.UnknownValueError:
            print("PocketSphinx could not understand audio")
            return  # Exit the function if PocketSphinx fails
        except sr.RequestError as e:
            print(f"PocketSphinx error; {e}")
            return # Exit the function if PocketSphinx fails

    except sr.UnknownValueError:
        print("Speech Recognition could not understand audio")
        return # Exit the function if audio is not understood

    # Check for the keyword only if a text was successfully recognized
    if keyword in text:
        print(f"keyword '{keyword}' detected! Triggering action...")
        trigger_action()
    else:
        print("Keyword not found.")

def trigger_action():
    # This function runs when the keyword is detected
    print("Action triggered!")
    webbrowser.open("http://www.google.com")

if __name__ == "__main__":
    recognize_speech()