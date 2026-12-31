"""RAG vs GraphRAG in miniature.

Naive RAG ranks chunks by shared words and returns the top one.
GraphRAG walks a small knowledge graph a fixed number of hops.
"""

DOCS = [
    "prov envía los pedidos ped1 y ped2",
    "ped1 es del cliente cli_a",
    "ped2 es del cliente cli_b",
]

grafo = {
    "prov": ["ped1", "ped2"],
    "ped1": ["cli_a"],
    "ped2": ["cli_b"],
}


def buscar_trozos(pregunta, k=1):
    """Naive RAG: rank chunks by how many words they share with the question."""
    palabras = set(pregunta.lower().split())
    ranked = sorted(DOCS, key=lambda d: len(palabras & set(d.split())), reverse=True)
    return ranked[:k]


def a_saltos(nodo, n):
    if n == 0:
        return {nodo}
    out = set()
    for v in grafo.get(nodo, []):
        out |= a_saltos(v, n - 1)
    return out


if __name__ == "__main__":
    pregunta = "qué clientes dependen de prov"
    print("Pregunta:", pregunta)
    print("RAG (top-1 trozo):", buscar_trozos(pregunta))
    print("GraphRAG (2 saltos):", sorted(a_saltos("prov", 2)))
