from flask import Flask, send_from_directory
from routes.characters import characters_bp
from routes.battle import battle_bp
from data import load_sample_data
import os

app = Flask(__name__)

app.register_blueprint(characters_bp, url_prefix="/api")
app.register_blueprint(battle_bp,     url_prefix="/api")

load_sample_data()

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)