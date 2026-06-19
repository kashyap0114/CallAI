from flask import Blueprint, request, jsonify
from twilio.rest import Client
from config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER, BASE_URL

call_bp = Blueprint('call', __name__, url_prefix='/call')

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

@call_bp.route('/make_call', methods=['POST'])
def make_call():
    data = request.json
    number = data.get("phone_number")
    
    if not number:
        return jsonify({"error": "Phone number is required"}), 400

    try:
        call = client.calls.create(
            to=number,
            from_=TWILIO_PHONE_NUMBER,
            url=f"{BASE_URL}/voice"
        )
        print("Call SID:", call.sid)
        return jsonify({"message": f"Calling {number}...", "sid": call.sid}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500