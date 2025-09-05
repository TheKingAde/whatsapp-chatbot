from quart import Quart, requests
from twilio.twiml.messaging_response import MessagingResponse

app = Quart(__name__)

app.route("/", methods=["POST"])
def wc_bot():
    user_msg = requests.values.get("Body", "").lower()
    response = MessagingResponse()
    msg = response.message(f"your message: {user_msg}")
    msg.body("whatsapp chatbot is working")
    return str(response)

if __name__ == "__main__":
    app.run()