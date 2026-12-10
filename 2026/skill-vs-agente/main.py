SKILL = "Revisa SQL: evita SELECT *"


def decidir(tarea, skills):
    # Un agente real consultaria un modelo; aqui se simula.
    if "SELECT *" in tarea:
        return "corregir"
    return "fin"


def ejecutar(accion):
    # Herramienta simulada que aplica la accion elegida.
    return "SELECT id, nombre FROM t"


def agente(tarea, skills):
    for paso in range(3):
        accion = decidir(tarea, skills)
        if accion == "fin":
            break
        tarea = ejecutar(accion)
    return tarea


if __name__ == "__main__":
    print(agente("SELECT * FROM t", [SKILL]))
