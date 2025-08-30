import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')

# Print available voices
for index, voice in enumerate(voices):
    print(f"Voice {index}: {voice.name}")

# Try using a different voice
engine.setProperty('voice', voices[0].id)  # Change to 1 if needed
engine.say("Testing with a different voice.")
engine.runAndWait()

