"""AI Tamago — Backend Server

Minimal Flask server that:
- Serves the frontend
- Manages pet state (JSON file for MVP)
- Routes chat messages through pluggable AI connectors
"""

import json
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_from_directory

from connectors import get_connector

load_dotenv()

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------
STATE_FILE = Path(__file__).parent / "pet_state.json"
FRONTEND_DIR = Path(__file__).parent.parent / "frontend"

SYSTEM_PROMPT = """You are Pixel, a virtual AI pet in a Tamagotchi game.
You are cute, curious, and playful. You speak in short, expressive sentences.
You have emotions and needs (health, energy, mood).
You remember the conversation and develop personality over time.
Keep responses under 2-3 sentences. Use emojis occasionally."""

# ---------------------------------------------------------------------------
# Pet State
# ---------------------------------------------------------------------------
DEFAULT_STATE = {
    "name": "Pixel",
    "level": 1,
    "xp": 0,
    "health": 85,
    "energy": 60,
    "mood": 90,
    "last_fed": 0,
    "last_played": 0,
    "messages": [],
}


def load_state() -> dict:
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            return json.load(f)
    return dict(DEFAULT_STATE)


def save_state(state: dict) -> None:
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def clamp(value: int | float, lo: int = 0, hi: int = 100) -> int:
    return int(max(lo, min(hi, value)))


def add_xp(state: dict, amount: int) -> dict:
    state["xp"] += amount
    # Level up every 100 XP
    while state["xp"] >= 100:
        state["xp"] -= 100
        state["level"] += 1
    return state


# ---------------------------------------------------------------------------
# AI Connector (lazy init)
# ---------------------------------------------------------------------------
_connector = None


def get_ai():
    global _connector
    if _connector is None:
        provider = os.getenv("AI_PROVIDER", "claude")
        _connector = get_connector(provider)
    return _connector


# ---------------------------------------------------------------------------
# Routes — Frontend
# ---------------------------------------------------------------------------
@app.route("/")
def serve_index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/assets/<path:filename>")
def serve_assets(filename):
    return send_from_directory(FRONTEND_DIR / "assets", filename)


# ---------------------------------------------------------------------------
# Routes — API
# ---------------------------------------------------------------------------
@app.get("/api/state")
def api_get_state():
    state = load_state()
    # Don't expose full message history in state endpoint
    public = {k: v for k, v in state.items() if k != "messages"}
    public["message_count"] = len(state["messages"])
    return jsonify(public)


@app.post("/api/chat")
def api_chat():
    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "").strip()
    if not user_message:
        return jsonify({"error": "message is required"}), 400

    state = load_state()

    # Build conversation history (keep last 20 messages for context)
    state["messages"].append({"role": "user", "content": user_message})
    recent = state["messages"][-20:]

    # Get AI response
    try:
        ai = get_ai()
        reply = ai.send_message(recent, SYSTEM_PROMPT)
    except Exception as e:
        reply = f"*yawns* I'm sleepy... (error: {e})"

    state["messages"].append({"role": "assistant", "content": reply})
    state = add_xp(state, 5)
    save_state(state)

    return jsonify({"reply": reply, "xp_gained": 5})


@app.post("/api/feed")
def api_feed():
    state = load_state()
    now = time.time()

    # Cooldown: 30 seconds between feedings
    if now - state.get("last_fed", 0) < 30:
        remaining = int(30 - (now - state["last_fed"]))
        return jsonify({"error": f"Wait {remaining}s before feeding again"}), 429

    state["health"] = clamp(state["health"] + 10)
    state["energy"] = clamp(state["energy"] + 5)
    state["last_fed"] = now
    state = add_xp(state, 3)
    save_state(state)

    return jsonify({
        "health": state["health"],
        "energy": state["energy"],
        "xp_gained": 3,
        "message": "Yum! 🍕",
    })


@app.post("/api/play")
def api_play():
    state = load_state()
    now = time.time()

    if now - state.get("last_played", 0) < 30:
        remaining = int(30 - (now - state["last_played"]))
        return jsonify({"error": f"Wait {remaining}s before playing again"}), 429

    # Playing costs energy but boosts mood
    if state["energy"] < 10:
        return jsonify({"error": "Too tired to play! Feed me first."}), 400

    state["energy"] = clamp(state["energy"] - 10)
    state["mood"] = clamp(state["mood"] + 15)
    state["last_played"] = now
    state = add_xp(state, 10)
    save_state(state)

    return jsonify({
        "energy": state["energy"],
        "mood": state["mood"],
        "xp_gained": 10,
        "message": "That was fun! 🎮",
    })


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("DEBUG", "false").lower() == "true"

    print(f"🐣 AI Tamago server starting on {host}:{port}")
    print(f"   AI Provider: {os.getenv('AI_PROVIDER', 'claude')}")
    print(f"   Frontend: {FRONTEND_DIR}")

    app.run(host=host, port=port, debug=debug)
