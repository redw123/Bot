from flask import Flask, request
import os
import requests

app = Flask(__name__)

# قراءة التوكن والمتغيرات من Secrets
PAGE_ACCESS_TOKEN = os.environ.get("PAGE_ACCESS_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN")

@app.route("/", methods=["GET"])
def verify():
    # تحقق من Webhook
    token_sent = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    if token_sent == VERIFY_TOKEN and challenge:
        return challenge
    return "Error: wrong token", 403

@app.route("/", methods=["POST"])
def webhook():
    data = request.get_json()
    if data.get("object") == "page":
        for entry in data.get("entry", []):
            for messaging_event in entry.get("messaging", []):
                if "message" in messaging_event:
                    sender_id = messaging_event["sender"]["id"]
                    send_message(sender_id, "مرحبا 👋 انا بوت المافيا")
    return "EVENT_RECEIVED", 200

def send_message(recipient_id, message_text):
    url = f"https://graph.facebook.com/v17.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"
    headers = {"Content-Type": "application/json"}
    data = {"recipient": {"id": recipient_id}, "message": {"text": message_text}}
    requests.post(url, headers=headers, json=data)

if __name__ == "__main__":
    print("✅ البوت شغال على http://0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
