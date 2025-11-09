import speech_recognition as sr

def recognize_speech(): #Initialize recognizer

 recognizer = st.Recognizert()

#Capture audio from the microphone

With sr.Microphone() as source:

 Print("Listening...")

 Audio=recognizer.listen(source)

Try:

 #Use Google Web Speech API to recognize the audio

 Text = recognizer.recognize_google(audio)

 print("You said:", text)

except sr.UnknownValueError:

 print("Sorry. I could not understand what you said.")

except st.RequestError as e:

 print("Sorry, could not request results from Google Speech Recognition service: [01" for

if __name__=="_main_"

 recognize_speech(
