# Speech recognition program with python the controles an arduino with on and off commands
import speech_recognition as sr
from pyfirmata import Arduino, util
import time

# --- Setup for Arduino ---


# Replace 'COM5' with wath you have either mac or windows
board = Arduino('COM5')
# Start a thread to read from the board
it = util.Iterator(board)
it.start()
# Get a reference to the onboard LED pin (pin 13) with an initial state of off
led_pin = board.get_pin('d:13:o').write(0)

# Create an instance of the recognizer
r = sr.Recognizer()

def recognize_speech():
    with sr.Microphone() as source:
        print("Listening for a command...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    text = ""
    try:
        text = r.recognize_google(audio).lower()
        print("Using Google's Web Speech API")
    except sr.RequestError:
        print("Google API unavailable, using PocketSphinx...")
        try:
            text = r.recognize_sphinx(audio).lower()
            print("Using offline PocketSphinx engine")
        except sr.UnknownValueError:
            print("PocketSphinx could not understand audio")
            return
        except sr.RequestError as e:
            print(f"PocketSphinx error; {e}")
            return
    except sr.UnknownValueError:
        print("Speech Recognition could not understand audio")
        return

    print("You said: " + text)

    # Check for the keywords and trigger actions
    if "on" in text:
        trigger_on()
    elif "off" in text:
        trigger_off()
    else:
        print("Keyword not found. Say 'on' or 'off'.")


def trigger_on():
    # This function turns the LED ON
    print("Action triggered: Turning LED ON")
    led_pin.write(1)
    
def trigger_off():
    # This function turns the LED OFF
    print("Action triggered: Turning LED OFF")
    led_pin.write(0)

if __name__ == "__main__":
    while True:
        recognize_speech()
        # Add a short delay to avoid overwhelming the system
        #webbrowser.open("http://www.google.com")
        time.sleep(1)