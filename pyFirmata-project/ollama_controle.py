import ollama
import speech_recognition as sr
from pyfirmata import Arduino

# --- Ollama Setup ---
model = "gemma:2b"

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
        # Use PocketSphinx for offline speech-to-text
        user_prompt = r.recognize_sphinx(audio).lower()
        print(f"You said: {user_prompt}")
        return user_prompt
    except sr.UnknownValueError:
        print("PocketSphinx could not understand audio")
        return ""

def process_prompt_with_gemma(prompt):
    """Uses the local Gemma model to identify the user's intent."""
    if not prompt:
        return ""
    
    # Use Ollama to send a prompt to the local Gemma model
    stream = ollama.chat(
        model=model,
        messages=[{'role': 'user', 'content': f"Analyze this prompt and respond only with either 'on' or 'off'.\nPrompt: {prompt}"}],
        stream=True,
    )

    response_text = ""
    for chunk in stream:
        response_text += chunk['message']['content']
        
    return response_text.strip().lower()

def send_command_to_arduino(command):
    """Sends 'on' or 'off' command to the Arduino."""
    if "on" in command:
        led_pin.write(1)
        print("LED turned ON.")
    elif "off" in command:
        led_pin.write(0)
        print("LED turned OFF.")
    else:
        print("Invalid command received.")

def main():
    try:
        while True:
            user_prompt = recognize_speech_from_mic()
            
            if user_prompt:
                command = process_prompt_with_gemma(user_prompt)
                send_command_to_arduino(command)
            
    except KeyboardInterrupt:
        print("\nProgram interrupted.")
    finally:
        board.exit()
        print("Board connection closed.")

if __name__ == "__main__":
    main()