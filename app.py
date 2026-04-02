# app.py
from flask import Flask, render_template
from routes.detect_route import detect_bp

app = Flask(__name__)

# Register blueprint
app.register_blueprint(detect_bp)

# Test ping route
@app.route("/ping")
def ping():
    return "pong"

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=8888)
