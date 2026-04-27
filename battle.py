import random

def calcular_poder(personaje):
    base = (
        personaje["fuerza"]       * 0.35 +
        personaje["agilidad"]     * 0.25 +
        personaje["magia"]        * 0.25 +
        personaje["conocimiento"] * 0.15
    )
    factor_azar = random.uniform(0.90, 1.10)
    return round(base * factor_azar, 2)

def simular_batalla(p1, p2):
    poder1 = calcular_poder(p1)
    poder2 = calcular_poder(p2)

    if poder1 > poder2:
        ganador  = p1
        perdedor = p2
    elif poder2 > poder1:
        ganador  = p2
        perdedor = p1
    else:
        return {
            "resultado": "EMPATE",
            "ganador": None,
            "personaje_1": {"nombre": p1["nombre"], "poder_calculado": poder1},
            "personaje_2": {"nombre": p2["nombre"], "poder_calculado": poder2},
            "resumen": "La batalla terminó en empate."
        }

    diferencia = round(abs(poder1 - poder2), 2)

    return {
        "resultado": "VICTORIA",
        "ganador": ganador["nombre"],
        "personaje_1": {
            "nombre": p1["nombre"],
            "raza": p1["raza"],
            "poder_calculado": poder1,
            "estadisticas": {
                "fuerza": p1["fuerza"],
                "agilidad": p1["agilidad"],
                "magia": p1["magia"],
                "conocimiento": p1["conocimiento"]
            }
        },
        "personaje_2": {
            "nombre": p2["nombre"],
            "raza": p2["raza"],
            "poder_calculado": poder2,
            "estadisticas": {
                "fuerza": p2["fuerza"],
                "agilidad": p2["agilidad"],
                "magia": p2["magia"],
                "conocimiento": p2["conocimiento"]
            }
        },
        "diferencia_de_poder": diferencia,
        "resumen": (
            f"{ganador['nombre']} ({ganador['raza']}) venció a "
            f"{perdedor['nombre']} ({perdedor['raza']}) "
            f"con una diferencia de poder de {diferencia} puntos."
        )
    }