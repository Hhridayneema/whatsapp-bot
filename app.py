from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import json

app = Flask(__name__)

with open("products.json") as f:
    products = json.load(f)

def find_product(message):
    message = message.lower()

    for key in products:
        if key in message:
            return products[key]
    return None


@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    incoming_msg = request.values.get("Body", "").lower()

    response = MessagingResponse()
    msg = response.message()

    if "hi" in incoming_msg or "hello" in incoming_msg:
        msg.body("Hi 👋 What are you looking for? (Krishna / Saree / Costume)")
    else:
        product = find_product(incoming_msg)

        if product:
            if product["available"]:
                msg.body(f"✅ Yes, we have {product['name']}!\n👉 {product['link']}")
            else:
                msg.body(f"❌ Sorry, {product['name']} is not available.")
        else:
            msg.body("Sorry, we couldn't find that item.")

    return str(response)


if __name__ == "__main__":
    app.run(debug=True)

    