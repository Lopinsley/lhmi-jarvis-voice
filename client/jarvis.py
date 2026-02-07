import os
import requests
import speech_recognition as sr
import time

# --- CONFIGURATION LHMI ---
OPENCLAW_URL = "http://79.137.73.93:8080/api/interact"
ELEVENLABS_KEY = "VOTRE_CLE_ICI"
VOICE_ID = "pNInz6obpgDQGcFmaJgB" # Voix Adam (Jarvis-like)

def speak(text):
    if not text: return
    print(f"Jarvis: {text}")
    try:
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"
        headers = {"xi-api-key": ELEVENLABS_KEY, "Content-Type": "application/json"}
        data = {"text": text, "model_id": "eleven_multilingual_v2"}
        res = requests.post(url, json=data, headers=headers)
        if res.status_code == 200:
            with open("res.mp3", "wb") as f:
                f.write(res.content)
            os.system("start res.mp3" if os.name == 'nt' else "mpg123 res.mp3")
    except Exception as e:
        print(f"Erreur audio: {e}")

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n[En attente...]")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)
    try:
        return r.recognize_google(audio, language="fr-FR")
    except:
        return None

if __name__ == "__main__":
    speak("Système Jarvis initialisé. À votre service, Monsieur.")
    while True:
        query = listen()
        if query and "jarvis" in query.lower():
            try:
                res = requests.post(OPENCLAW_URL, json={"message": query, "agent": "jarvis"})
                reply = res.json().get("reply")
                speak(reply)
            except:
                speak("Je n'arrive pas à joindre le serveur principal, Monsieur.")
