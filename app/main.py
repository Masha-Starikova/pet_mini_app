from flask import Flask, request, jsonify
from werkzeug.exceptions import BadRequest
from app.game_state import get_player, init_player
from app.logic import press_gas, refill_fluid  # refill_fluid(player, fluid: str)
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # если фронт на другом домене/порте

def require_json():
    if not request.is_json:
        raise BadRequest("Expected Content-Type: application/json")
    return request.get_json(silent=True) or {}

@app.route("/press", methods=["POST"])
def press():
    body = require_json()
    user_id = body.get("user_id")
    if user_id is None:
        raise BadRequest("Missing 'user_id'")
    player = get_player(int(user_id))
    updated = press_gas(player)
    return jsonify(updated.model_dump())

@app.route("/status", methods=["GET"])
def status():
    user_id = request.args.get("user_id")
    if user_id is None:
        raise BadRequest("Missing 'user_id' query param")
    player = get_player(int(user_id))
    return jsonify(player.model_dump())

@app.route("/refill", methods=["POST"])
def refill():
    """
    Твоя финальная модель дозаправки: один 'fluid' за вызов, +2 за тик удержания.
    Ожидаем JSON: {"user_id": 123, "fluid": "Масло двигателя"}
    """
    body = require_json()
    user_id = body.get("user_id")
    fluid = body.get("fluid")
    if user_id is None:
        raise BadRequest("Missing 'user_id'")
    if not fluid:
        raise BadRequest("Missing 'fluid' (строка названия жидкости)")

    player = get_player(int(user_id))
    updated = refill_fluid(player, str(fluid))
    return jsonify(updated.model_dump())

@app.route("/reset", methods=["POST"])
def reset():
    body = require_json()
    user_id = body.get("user_id")
    if user_id is None:
        raise BadRequest("Missing 'user_id'")
    player = init_player(int(user_id))
    return jsonify(player.model_dump())

# Для прода: запускай за gunicorn/uvicorn; debug=False
if __name__ == "__main__":
    app.run(debug=True)
