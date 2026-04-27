# data.py

characters_db = []
id_counter = [1]

def get_next_id():
    current = id_counter[0]
    id_counter[0] += 1
    return current

def load_sample_data():
    # GOKU — Saiyan puro, máxima fuerza y Ki (magia)
    characters_db.append({
        "id": get_next_id(),
        "nombre": "Goku",
        "color_piel": "claro",
        "raza": "Saiyan",
        "fuerza": 99,
        "agilidad": 95,
        "magia": 90,       # Ki / energía
        "conocimiento": 75
    })
    # VEGETA — Príncipe Saiyan, orgulloso y poderoso
    characters_db.append({
        "id": get_next_id(),
        "nombre": "Vegeta",
        "color_piel": "claro",
        "raza": "Saiyan",
        "fuerza": 97,
        "agilidad": 90,
        "magia": 85,
        "conocimiento": 88
    })
    # PICCOLO — Namekiano, sabio y táctico
    characters_db.append({
        "id": get_next_id(),
        "nombre": "Piccolo",
        "color_piel": "verde",
        "raza": "Namekiano",
        "fuerza": 80,
        "agilidad": 82,
        "magia": 78,
        "conocimiento": 95
    })
