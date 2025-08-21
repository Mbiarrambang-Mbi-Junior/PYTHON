# Speech recognision programm with python
import speech_recognition as sr

# Create an instance of the recognizer
r = sr.Recognizer()

# Use the microphone as the audio source
with sr.Microphone() as source:
    print("Say something...")
    # Adjust for ambient noise to improve accuracy
    r.adjust_for_ambient_noise(source)
    # Listen to the audio from the microphone
    audio = r.listen(source)

try:
    #Use PocketSphinx engine for offline recognition
    text = r.recognize_sphinx(audio)
    
    
    if text:
        print("using offline Pocketsphinx engine")
        print("You said: " + text) 
        
    else:
         # Recognize the speech using Google's Web Speech API
        text = r.recognize_google(audio)
        print("You said: " + text)
        print("Using Google's Web Speech API")
    
          
except sr.UnknownValueError:
    print("Speech Recognition could not understand audio")
except sr.RequestError as e:
    print(f"Could not request results from Speech Recognition service; {e}")
