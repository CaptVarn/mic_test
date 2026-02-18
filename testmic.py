import speech_recognition as sr

# List available microphones
print("🎧 Available microphones:")
for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"{i}: {name}")

# Choose a microphone device (0 is default, change if needed)
mic_index = 2  # ← Change this if your mic is not default

# Create recognizer and use selected mic
recognizer = sr.Recognizer()

try:
    with sr.Microphone(device_index=mic_index) as source:
        print("\n🎤 Calibrating for background noise... (1 sec)")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("\n🎤 Listening... Say something.")
        audio = recognizer.listen(source, timeout=10)

    print("🧠 Recognizing...")
    text = recognizer.recognize_google(audio)
    print("✅ You said:", text)

except sr.UnknownValueError:
    print("❌ Sorry, I couldn't understand what you said.")
except sr.RequestError as e:
    print(f"⚠️ Request error from Google Speech API: {e}")
except Exception as e:
    print(f"⚠️ Microphone or speech error: {e}")