from flask import Blueprint, request, jsonify
from data import characters_db, get_next_id

characters_bp = Blueprint("characters", __name__)

@characters_bp.route("/personajes", methods=["POST"])
def crear_personaje():
    body = request.get_json()
    campos = ["nombre", "color_piel", "raza", "fuerza", "agilidad", "magia", "conocimiento"]
    for campo in campos:
        if campo not in body:
            return jsonify({"error": f"El campo '{campo}' es obligatorio"}), 400
    for stat in ["fuerza", "agilidad", "magia", "conocimiento"]:
        if not isinstance(body[stat], (int, float)) or not (0 <= body[stat] <= 100):
            return jsonify({"error": f"'{stat}' debe ser un número entre 0 y 100"}), 400
    nuevo = {
        "id": get_next_id(),
        "nombre": body["nombre"],
        "color_piel": body["color_piel"],
        "raza": body["raza"],
        "fuerza": body["fuerza"],
        "agilidad": body["agilidad"],
        "magia": body["magia"],
        "conocimiento": body["conocimiento"]
    }
    characters_db.append(nuevo)
    return jsonify({"mensaje": "Personaje creado", "personaje": nuevo}), 201

@characters_bp.route("/personajes", methods=["GET"])
def listar_personajes():
    return jsonify({"total": len(characters_db), "personajes": characters_db}), 200

@characters_bp.route("/personajes/<int:id>", methods=["GET"])
def obtener_personaje(id):
    personaje = next((p for p in characters_db if p["id"] == id), None)
    if not personaje:
        return jsonify({"error": f"No existe un personaje con id {id}"}), 404
    return jsonify(personaje), 200

@characters_bp.route("/personajes/<int:id>", methods=["PUT"])
def actualizar_personaje(id):
    personaje = next((p for p in characters_db if p["id"] == id), None)
    if not personaje:
        return jsonify({"error": f"No existe un personaje con id {id}"}), 404
    body = request.get_json()
    for campo in ["nombre", "color_piel", "raza", "fuerza", "agilidad", "magia", "conocimiento"]:
        if campo in body:
            personaje[campo] = body[campo]
    return jsonify({"mensaje": "Personaje actualizado", "personaje": personaje}), 200

@characters_bp.route("/personajes/<int:id>", methods=["DELETE"])
def eliminar_personaje(id):
    personaje = next((p for p in characters_db if p["id"] == id), None)
    if not personaje:
        return jsonify({"error": f"No existe un personaje con id {id}"}), 404
    characters_db.remove(personaje)
    return jsonify({"mensaje": f"Personaje '{personaje['nombre']}' eliminado correctamente"}), 200