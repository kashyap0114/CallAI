from flask import Blueprint, request, jsonify
from twilio.twiml.voice_response import VoiceResponse, Gather
from ai_logic import generate_ai_response
from config import BASE_URL

voice_bp = Blueprint('voice', __name__)

user_state = {}
call_logs = {} 

@voice_bp.route('/api/logs', methods=['GET'])
def get_logs():
    return jsonify(call_logs)

@voice_bp.route('/voice', methods=['GET', 'POST'])
def voice():
    response = VoiceResponse()
    
    call_sid = request.values.get('CallSid')
    phone_number = request.values.get('To')

    user_state[call_sid] = {
        "phone": phone_number,
        "messages": [], 
        "ui_logs": []   
    }
    
    if phone_number and phone_number not in call_logs:
        call_logs[phone_number] = []

    # A conversational greeting that invites the user to share their interests
    greeting = (
        "Hi there! This is CallAI. We are reaching out to tech enthusiasts today "
        "to help them level up their skills. To start off, what kind of technologies "
        "or programming languages are you most excited to learn right now?"
    )
    
    user_state[call_sid]["messages"].append({"role": "assistant", "content": greeting})
    user_state[call_sid]["ui_logs"].append({"role": "AI", "text": greeting})
    
    if phone_number:
        call_logs[phone_number] = user_state[call_sid]["ui_logs"]

    gather = Gather(
        input='speech',
        action=f"{BASE_URL}/process_speech",
        speechTimeout='auto'
    )
    gather.say(greeting)
    response.append(gather)

    return str(response)

@voice_bp.route('/process_speech', methods=['POST'])
def process_speech():
    user_input = request.values.get('SpeechResult', '').lower()
    call_sid = request.values.get('CallSid')
    phone_number = request.values.get('To')

    print("User said:", user_input)
    response = VoiceResponse()

    if call_sid not in user_state:
        user_state[call_sid] = {"phone": phone_number, "messages": [], "ui_logs": []}

    state = user_state[call_sid]

    # 1. Add User's speech to the history
    state["messages"].append({"role": "user", "content": user_input})
    state["ui_logs"].append({"role": "User", "text": user_input})

    # 2. Ask local Ollama for a reply
    reply = generate_ai_response(state["messages"])

    # 3. Add AI's reply to the history
    state["messages"].append({"role": "assistant", "content": reply})
    state["ui_logs"].append({"role": "AI", "text": reply})
    
    # 4. Update the dashboard logs
    if phone_number:
        call_logs[phone_number] = state["ui_logs"]

    # 5. Speak the reply back to the user
    response.say(reply)

    # 6. Smart Hangup Logic
    if "goodbye" in reply.lower() or "have a great day" in reply.lower():
        response.hangup()
    else:
        gather = Gather(
            input='speech',
            action=f"{BASE_URL}/process_speech",
            speechTimeout='auto'
        )
        response.append(gather)

    return str(response)