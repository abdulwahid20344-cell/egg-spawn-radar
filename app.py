
from flask import Flask, request, jsonify
import os

app = Flask(__name__)

GAME_URL = "https://www.roblox.com/games/107778070777162/Steal-an-Egg"

@app.route("/")
def home():
    return """
    <h1>🥚 EGG SPAWN RADAR</h1>
    <h2>🔥 PREMIUM ALERT 🔥</h2>
    <p>Status: ONLINE</p>
    <p>Waiting for spawn data...</p>
    """

@app.route("/spawn", methods=["POST"])
def spawn():
    data = request.get_json(silent=True) or {}

    egg = data.get("egg", "UNKNOWN")
    area = data.get("area", "UNKNOWN")
    speed = data.get("speed", "UNKNOWN")

    message = f"""
🔥 PREMIUM EGG SPAWN ALERT 🔥

🥚 EGG: {egg}
📍 AREA: {area}
🟢 STATUS: SPAWNED!
⚡ SPEED: {speed}

🎮 JOIN GAME:
{GAME_URL}
"""

    print(message)

    return jsonify({
        "status": "success",
        "message": message
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
