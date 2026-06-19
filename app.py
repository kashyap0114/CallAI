from flask import Flask, render_template
from routes.call_routes import call_bp
from routes.voice_routes import voice_bp

app = Flask(__name__)

# Register Blueprints
app.register_blueprint(call_bp)
app.register_blueprint(voice_bp)

# Serve the Frontend UI
@app.route('/')
def home():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(port=5000, debug=True)