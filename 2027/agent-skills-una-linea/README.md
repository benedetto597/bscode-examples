# Agent Skills: one line decides

A tiny simulation of how Agent Skills are chosen. Each skill is a folder with a `SKILL.md` file: a header with `name` and a one-line `description`, then the full instructions.

- `crear_indice` reads only the description of every skill (what the agent keeps in context at startup).
- `elegir` compares the words of a request with each description and loads the full body only for the skill that matches.

The word matching is a deliberate simplification: a real agent uses the model itself to decide, but the point is the same: the description line is what gets the skill picked.

Run:

```
python main.py
```

No third-party packages needed.

## Resumen

Simula cómo un agente lee solo la línea de descripción de cada SKILL.md y carga las instrucciones completas únicamente de la skill que coincide con tu pedido.

## Run

```bash
python main.py
```
