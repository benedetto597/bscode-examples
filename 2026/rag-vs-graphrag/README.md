# RAG vs GraphRAG in miniature

A dependency-free sketch of the difference between the two approaches.

- `buscar_trozos` is a naive RAG retriever: it ranks text chunks by shared words and returns the best one. For the question "which customers depend on prov" it returns the chunk about the supplier, which does not name any customer.
- `a_saltos` walks a tiny knowledge graph (supplier -> orders -> customers) and returns the nodes exactly `n` hops away. Two hops from `prov` gives `cli_a` and `cli_b`.

Real systems use embeddings and an LLM to extract the graph; this example only shows the retrieval idea.

## Run

```
python main.py
```

## Resumen

Compara un recuperador RAG ingenuo con un recorrido de dos saltos sobre un grafo de conocimiento.

## Run

```bash
python main.py
```
