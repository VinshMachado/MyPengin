import speech_recognition as sr
recognizer = sr.Recognizer()
'''


with sr.Microphone() as mic:
    recognizer.adjust_for_ambient_noise(mic, duration=1)

while True:
    try:
        with sr.Microphone() as mic:
            print("Listening...")

            audio = recognizer.listen(mic)

            text = recognizer.recognize_google(audio)

            text = text.lower()

            print("You said:", text)

    except sr.UnknownValueError:
        print("Couldn't understand audio")

    except sr.RequestError as e:
        print("API error:", e)

    except KeyboardInterrupt:
        print("Stopped listening")
        break
        
        '''


recognizer = sr.Recognizer()

with sr.Microphone() as source:
  print("Adjusting for ambient noise...")
  recognizer.adjust_for_ambient_noise(source, duration=0.5)
  print("Listening...")
  audio = recognizer.listen(source)

try:
  text = recognizer.recognize_google(audio)
  print("You said:", text)
except sr.UnknownValueError:
  print("Could not understand audio.")
except sr.RequestError as e:
  print("API error:", e)