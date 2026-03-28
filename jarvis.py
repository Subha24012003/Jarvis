import sys
import io
import pyttsx3
import speech_recognition as sr
import datetime
import os 
import wikipedia 
import webbrowser
import cv2
import random
from requests import get
import pywhatkit as kit
import pyjokes
import pyautogui
import time
import requests
import instaloader 
import psutil

engine=pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
#print(voices[0].id)
engine.setProperty('voices',voices[0].id)
    
    
def speak(audio):
    engine.say(audio)
    engine.runAndWait()
    
def takecommand():    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("listening....")
        r.pause_threshold = 1
        audio = r.listen(source)
        
    try:
        print("Recognizing....")
        query = r.recognize_google(audio,language ='en-in')
        print(f"user said: {query}\n")
        
    except Exception as e:
        speak("Say that again please")
        return "none"
    return query
        
    
   
def wish():
    hour = int(datetime.datetime.now().hour)
    
    if hour>=0 and hour<=12:
        speak("good morning sir")
    elif hour>12 and hour<18:
        speak("good afternoon sir") 
    else:
        speak("good evening sir")
    speak("I am Your AI companion. please tell me how can i help you?")   
    
def news():
    main_url="https://newsapi.org/v2/everything?q=tesla&from=2024-11-26&sortBy=publishedAt&apiKey=ac8a81f569074e70b9bec99902ed8664"      
    
    main_page = requests.get(main_url).json()
    articles = main_page["articles"]
    head = []
    day=["first","second","third","fourth","fifth","sixth","seventh","eighth","ninth","tenth"] 
    for ar in articles:
        head.append(ar["title"])
    for i in range (len(day)):
        speak(f"today's {day[i]} news is:{head[i]}") 
        
    
    
if __name__ == "__main__":
    
    wish()
    while True:
    #if 1:    
        query = takecommand().lower()
        
        #logic building for tasks
        if 'wikipedia' in query:
            speak('Searching wikipedia....')
            query= query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=4)
            speak("According to wikipedia")
            
            speak(results)
        
        elif 'open youtube' in query:
            webbrowser.open("youtube.com") 
               
        elif 'open stackoverflow' in query:
            webbrowser.open("stackoverflow.com") 
               
        elif 'open google' in query:
            speak("Sir. what should i search on google")
            cm = takecommand().lower()
            webbrowser.open(f"{cm}") 
            
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%I:%M:%S %p")
            speak(f" sir the time is {strTime}")
            
        elif "battery" in query or "battery percentage" in query:
            battery = psutil.sensors_battery()
            percent = battery.percent
            speak(f"Sir, you system is at {percent} percent battery.")
            
        elif 'open code' in query:
            codepath="C:\\Users\\SUBHA GORAI\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codepath)
        
        elif 'open powerpoint' in query:
            npath="C:\\Program Files\\Microsoft Office\\root\\Office16\\POWERPNT.EXE"
            os.startfile(npath)
            
        elif 'open word' in query:
            mpath="C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE"
            os.startfile(mpath)
            
        elif 'open notepad' in query:
            spath="C:\\Program Files\\Notepad++\\notepad++.exe"
            os.startfile(spath)
        
        elif 'command prompt' in query:
            os.system('start cmd')
            
        elif 'open camera' in query:
            cap= cv2.VideoCapture(0)
            while True:
                ret, img = cap.read()
                cv2.imshow('webcam',img)
                k = cv2.waitKey(50)
                if k==27:
                    break;
            cap.release()
            cv2.destroyAllWindows()
            
            
        elif  'play music' in query:
            music_dir ="D:\\music"
            songs = os.listdir(music_dir)
            rd = random.choice(songs)
            os.startfile(os.path.join(music_dir,rd))
            
        elif 'ip address' in query:
            ip = get('https://api.ipify.org').text
            print(ip)
            speak(f"your ip addresss is {ip}")
            
        elif "where am i" in query or "where we are" in query:
            speak("wait sir, let me check")
            try:
                ipAdd = requests.get('https://api.ipify.org').text
                print(ipAdd)
                url = 'https://get.geojs.io/v1/ip/geo/'+ipAdd+'.json'
                geo_requests= requests.get(url)
                geo_data = geo_requests.json()
                city = geo_data['city']
                state = geo_data['state']
                country=geo_data['country']
                speak(f"sir am not sure, but I think we are in{city} city of state{state} in  {country}country")
            except Exception as e:
                speak("Sorry sir, Due to network issue I am not able to detect out location")
                pass
                
        elif "instagram profile" in query or "profile on instagram" in query:
            speak("Sir please enter the user id")
            name = input("Enter user id:")
            printf("User ID: {name}")
            webbrowser.open(f"www.instagram.com/{name}")
            speak(f"Sir here is the profile of the user{name}")
            time.sleep(5)
            speak("Sir would you like to download profile picture of this account.")
            condition = takecommand().lower()
            if "yes" in condition:
                mod = instaloader.Instaloader()
                mod.download_profile(name, profile_pic_only = True)
                Speak("Sir, I am done, profile picture is saved in our main folder.")
            else:
                pass
                   
        elif "open facebook" in query:
            webbrowser.open("facebook.com")
            
        elif "play on youtube" in query:
            kit.playonyt("See you again")
            
        elif"open whatsapp" in query:
            webbrowser.open("web.whatsapp.com")
            
        elif "send whatsapp message" in query:
            kit.sendwhatmsg("+917363037270","this is testing protocol",14,41)
            speak("message has been sent")
            
        elif "set alarm" in query:
            nn = int(datetime.datetime.now().hour)
            if nn == 22:
                music_dir="D:\\music"
                songs = os.listdir(music_dir)
                os.startfile(os.path.join(music_dir, songs[0]))
                
        elif "switch the window" in query:
            pyautogui.keyDown("alt")
            pyautogui.press("tab")
            time.sleep(1)
            pyautogui.keyUp("alt")
            
        elif "tell me news" in query:
            speak("please wait sir, fetching the news")
            news()
                
        elif "tell me a joke" in query:
            joke=pyjokes.get_joke()
            speak(joke)
            
        elif "no thanks" in query:
            speak("thanks for using me Sir, have a good day.")
            sys.exit()
            
            
        elif"shut down the system" in query:
            os.system("shutdown /s /t 5")
            
        elif"restart the system" in query:
            os.system("shutdown /r /t 5")
            
        elif "sleep the system" in query:
            os.system("rund1132.exe powrprof.dll,SetSuspendState 0,1,0")
            
        
        speak("Sir, do you have any other work")
            
            