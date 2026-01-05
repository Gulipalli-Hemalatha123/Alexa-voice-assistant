#part1:Take user voice an convert it to text
#part2:process the text an give some result
#part3:convert result(text) into voice

import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
from datetime import datetime
import pyjokes
def say(answer):
    engine=pyttsx3.init()
    voices=engine.getProperty('voices')
    engine.setProperty('voice',voices[1].id)
    engine.say(answer)
    engine.runAndWait()
def processQuestion(question):
    if "what are you doing" in question:
            print("I am waiting for your question")
            say("I am waiting for your question")
            return True
          
    elif "How are you" in question:
            print("I am good thank you.How can I help you")
            say("I am good thank you.How can I help you")
            return True
    elif 'play' in question:
            question=question.replace('play','')
            pywhatkit.playonyt(question)
            return True
    elif "who is" in question:
            question=question.replace("who is",'')
            a=wikipedia.summary(question,2)
            print(a)
            say(a)
            return True
    elif "time" in question:
            time=datetime.today().time().strftime("%I:%M %p")
            print(time)
            say(time)
            return True
    elif "jokes" in question:
            joke=pyjokes.get_joke()
            print(joke)
            say(joke)
            return True
    elif "bye" in question:
        say("Bye bye")
        return False
    else:
        print("I didn't get your question,can you say that again ")
        return True
def getQuestion():
    r=sr.Recognizer()

    with sr.Microphone() as source:
        print('say something')
        audio=r.listen(source)
    try:
        print(r.recognize_google(audio))
        question=r.recognize_google(audio)
        if 'Alexa' in question:
            question=question.replace('Alexa',' ')
            print(question)
            return question
        
        else:
            print("you are not talking me carry on ")
            return "notwithme"
    except sr.UnknownValueError:
        print("sorry I can't get your question")
canAskQuestion=True
while canAskQuestion:
    question=getQuestion() 
    if(question=="notwithme"):
        say("Ok carry on your friends,bye!")
        canAskQuestion=False
    else:
        canAskQuestion=processQuestion(question)

