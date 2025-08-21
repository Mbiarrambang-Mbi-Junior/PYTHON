import google.generativeai as genai
from pyfirmata import Arduino
import speech_recognition as sr

# --- Gemini API Configuration ---
# Get your API key from Google AI Studio
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel('gemini-1.5-flash')

# --- Arduino Setup ---
# Replace 'COM3' with your Arduino's port
board = Arduino('COM3')
led_pin = board.get_pin('d:13:o')
print("Board connected. Ready to control the LED.")

# --- Speech Recognition Setup ---
r = sr.Recognizer()

def recognize_speech_from_mic():
    """Listens for a voice command and returns the transcribed text."""
    with sr.Microphone() as source:
        print("Listening for a command...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        # Use Google's service to recognize speech
        user_prompt = r.recognize_google(audio).lower()
        print(f"You said: {user_prompt}")
        return user_prompt
    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        return ""

def process_prompt_with_gemini(prompt):
    """Uses Gemini to identify the user's intent."""
    if not prompt:
        return ""
    response = model.generate_content(
        f"Analyze this prompt and respond only with either 'on' or 'off'.\nPrompt: {prompt}"
    )
    return response.text.strip().lower()

def send_command_to_arduino(command):
    """Sends 'on' or 'off' command to the Arduino."""
    if command == "on":
        led_pin.write(1)
        print("LED turned ON.")
    elif command == "off":
        led_pin.write(0)
        print("LED turned OFF.")
    else:
        print("Invalid command received.")

def main():
    try:
        while True:
            user_prompt = recognize_speech_from_mic()
            
            # If a command was successfully recognized
            if user_prompt:
                command = process_prompt_with_gemini(user_prompt)
                send_command_to_arduino(command)
            
    except KeyboardInterrupt:
        print("\nProgram interrupted.")
    finally:
        # Clean up the board connection
        board.exit()
        print("Board connection closed.")

if __name__ == "__main__":
    main()