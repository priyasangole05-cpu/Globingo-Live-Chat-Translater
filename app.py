from flask import Flask, render_template, request
from flask_socketio import SocketIO, join_room, emit
from deep_translator import GoogleTranslator

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-for-deployment"
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

LANGUAGES = {
    "English": "en", "Hindi": "hi", "Marathi": "mr", "Spanish": "es",
    "French": "fr", "German": "de", "Japanese": "ja", "Arabic": "ar"
}

@app.route("/")
def index():
    return render_template("index.html", languages=LANGUAGES)

@socketio.on("join")
def handle_join(data):
    username = (data.get("username") or "Guest").strip()[:24]
    room = (data.get("room") or "general").strip()[:32]
    language = data.get("language", "en")
    if language not in LANGUAGES.values():
        language = "en"
    join_room(room)
    emit("system", {"text": f"{username} joined #{room}."}, to=room)
    emit("joined", {"username": username, "room": room, "language": language})

@socketio.on("chat_message")
def handle_message(data):
    username = (data.get("username") or "Guest").strip()[:24]
    room = (data.get("room") or "general").strip()[:32]
    target_language = data.get("language", "en")
    message = (data.get("message") or "").strip()[:1000]
    if not message:
        return
    if target_language not in LANGUAGES.values():
        target_language = "en"
    try:
        translated = GoogleTranslator(source="auto", target=target_language).translate(message)
    except Exception:
        translated = "Translation unavailable. Original: " + message
    emit("chat_message", {
        "username": username,
        "original": message,
        "translated": translated,
        "language": next((name for name, code in LANGUAGES.items() if code == target_language), "English")
    }, to=room)

if __name__ == "__main__":
    socketio.run(app, host="127.0.0.1", port=5000, debug=True)
