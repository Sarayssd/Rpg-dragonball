from flask import Blueprint, request, jsonify
from data import characters_db
from battle import simular_batalla

battle_bp = Blueprint("battle", __name__)

@battle_bp.route("/batalla", methods=["POST"])
def batalla():
    body = request.get_json()
    if "personaje_1_id" not in body or "personaje_2_id" not in body:
        return jsonify({"error": "Debes enviar 'personaje_1_id' y 'personaje_2_id'"}), 400
    id1 = body["personaje_1_id"]
    id2 = body["personaje_2_id"]
    if id1 == id2:
        return jsonify({"error": "Un personaje no puede batallar contra sí mismo"}), 400
    p1 = next((p for p in characters_db if p["id"] == id1), None)
    p2 = next((p for p in characters_db if p["id"] == id2), None)
    if not p1:
        return jsonify({"error": f"No existe personaje con id {id1}"}), 404
    if not p2:
        return jsonify({"error": f"No existe personaje con id {id2}"}), 404
    resultado = simular_batalla(p1, p2)
    return jsonify(resultado), 200
  