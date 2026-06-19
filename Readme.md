# CallAI 
**An Autonomous AI Outbound Calling Assistant & Tech Learning Advisor**

CallAI is a full-stack, real-time voice AI application. It acts as an interactive tech learning advisor that places outbound phone calls, listens to the user's responses, and dynamically suggests programming resources (like courses for Python, Full-Stack, and AI/ML).

By utilizing local LLM inference, it achieves near-instant response times with absolute data privacy and zero API token costs.

---

## 🚀 Key Features
* **Interactive Voice Conversations:** Transcribes user speech to text and synthesizes AI responses to speech in real-time.
* **Context-Aware Memory:** The AI remembers the entire conversation history, allowing for fluid, natural dialogue without rigid menus.
* **Zero-Cost Local AI:** Powered by Llama 3.2 running locally via Ollama, eliminating expensive third-party LLM generation fees.
* **Smart Hangup Logic:** The system autonomously detects when a conversation concludes and gracefully ends the call.
* **Live Web Dashboard:** A sleek, glassmorphism SPA dashboard built with Vanilla JS and Tailwind CSS to initiate calls and monitor live transcripts.

---

## 🏗️ Architecture & Call Flow

```text
┌─────────────┐      1. Trigger call       ┌─────────────┐
│  Dashboard  │ ──────────────────────────▶ │   Flask     │
│ (index.html)│                              │   Backend   │
└─────────────┘                              └──────┬──────┘
                                                      │ 2. POST /call
                                                      ▼
                                              ┌─────────────┐
                                              │ Twilio Voice │
                                              │     API      │
                                              └──────┬──────┘
                                                      │ 3. Dials user, plays TwiML
                                                      ▼
                                              ┌─────────────┐
                                              │  User Phone  │
                                              └──────┬──────┘
                                                      │ 4. Speech → Twilio STT
                                                      ▼
                                              ┌─────────────┐
                                              │/voice webhook│
                                              │(voice_routes)│
                                              └──────┬──────┘
                                                      │ 5. Transcript → ai_logic.py
                                                      ▼
                                              ┌─────────────┐
                                              │   Ollama     │
                                              │ (Llama 3.2)  │
                                              └──────┬──────┘
                                                      │ 6. AI response text
                                                      ▼
                                              ┌─────────────┐
                                              │ TwiML <Say>  │
                                              │ spoken back  │
                                              └─────────────┘
```

Ngrok tunnels the local Flask server so Twilio's webhooks can reach `localhost` during development.

---

## 🛠️ Technology Stack
* **Backend:** Python, Flask
* **Telephony & Speech:** Twilio API (Voice, TwiML, Speech-to-Text)
* **AI Engine:** Ollama (Llama 3.2 - 3B Parameter Model)
* **Frontend:** HTML5, CSS3 (Tailwind via CDN), JavaScript
* **Networking:** Ngrok (Secure tunneling)

---

## ✅ Prerequisites
Before running CallAI, make sure you have:
* Python 3.10+
* [Ollama](https://ollama.com) installed locally, with the Llama 3.2 model pulled:
  ```bash
  ollama pull llama3.2
  ```
* A [Twilio](https://www.twilio.com) account with:
  * A purchased phone number capable of voice calls
  * Account SID and Auth Token
* [Ngrok](https://ngrok.com) installed (free tier is fine) for exposing your local server
* A verified caller ID / target phone number (required on Twilio trial accounts)

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/ai-call-assistant.git
cd ai-call-assistant

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Pull the local LLM
ollama pull llama3.2

# 5. Configure environment variables (see below)
cp .env.example .env
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root with the following keys:

```env
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+1XXXXXXXXXX
TARGET_PHONE_NUMBER=+1XXXXXXXXXX
NGROK_URL=https://your-ngrok-subdomain.ngrok-free.app
OLLAMA_MODEL=llama3.2
FLASK_PORT=5000
```

> ⚠️ `.env` is git-ignored — never commit real credentials.

---

## ▶️ Running the App

```bash
# 1. Start Ollama (if not already running as a service)
ollama serve

# 2. Start ngrok to expose your local Flask server
ngrok http 5000

# 3. Copy the generated ngrok HTTPS URL into your .env as NGROK_URL,
#    and set it as the webhook URL for your Twilio phone number
#    (Twilio Console → Phone Numbers → Active Number → Voice Webhook)

# 4. Run the Flask server
python app.py
```

Then open `http://localhost:5000` to access the dashboard and trigger an outbound call.

---