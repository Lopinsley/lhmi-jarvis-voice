# LHMI Jarvis Voice Interface 🎙️

Système de liaison vocale entre un hardware local (PC/Raspberry Pi) et le serveur central LHMI via OpenClaw.

## Installation Client (Local)
1. Installer les dépendances : `pip install requests speechrecognition pyaudio`
2. Configurer la clé ElevenLabs dans `client/jarvis.py`
3. Lancer : `python client/jarvis.py`

## Déploiement Serveur (VPS)
1. Ouvrir le port 8080
2. Lancer le bridge : `python3 server/bridge.py`
