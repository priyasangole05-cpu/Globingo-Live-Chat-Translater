# GloBingo Live Chat Translator

A Python/Flask + Socket.IO demo for room-based live messaging with automatic translation.

## Features
- Join a named chat room with a display name.
- Send messages to everyone connected to the same room.
- Translate each message into the sender's selected language.
- Supports English, Hindi, Marathi, Spanish, French, German, Japanese and Arabic.
- Simple browser interface.

## Requirements
- Python 3.10 or newer
- Internet connection (translation service and Socket.IO browser library require internet)

## Run on Windows
1. Extract the ZIP and open this folder in VS Code.
2. Open Terminal > New Terminal.
3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
4. Activate it:
   ```bash
   venv\Scripts\activate
   ```
5. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
6. Start the app:
   ```bash
   python app.py
   ```
7. Open http://127.0.0.1:5000 in your browser.
8. To test multiple participants on one computer, open the same URL in two browser windows, join the same room with different names, and send messages.

## Important limitations
- This is a working-style learning prototype, not a production messaging service.
- Translation uses the unofficial Google Translate endpoint through `deep-translator`; it needs internet and may fail or be rate-limited.
- For this demo, translation is selected by the sender and the same translated result is broadcast to the room. A production version should store each participant's language preference and translate separately for each recipient.
- No user accounts, persistent message history, encryption, moderation, or deployment configuration are included.
- Test the app in your own environment before publishing or describing it as completed project work.
