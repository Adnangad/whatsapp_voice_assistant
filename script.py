import speech_recognition as sr


r = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        audio = r.listen(source)
    return audio

def text_to_speech(audio):
    try:
        text = r.recognize_google(audio)
        return(text)
    except sr.UnknownValueError:
        return "Didn't get that"
    except Exception as e:
        print("Error is:: ", e)
        return "Unable to perform at this time"