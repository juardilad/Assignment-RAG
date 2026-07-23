import argparse

from src.graph import build_graph


def ask(graph, question: str) -> dict:
    return graph.invoke({"question": question})


def print_result(result: dict) -> None:
    print(f"\nRespuesta: {result['answer']}")
    print("\nFuentes:")
    for i, doc in enumerate(result["context"], start=1):
        source = doc.metadata.get("source", "desconocida")
        print(f"  [{i}] {source}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Consulta al sistema RAG")
    parser.add_argument("question", nargs="?", type=str, help="Pregunta a realizar")
    args = parser.parse_args()

    graph = build_graph()

    if args.question:
        print_result(ask(graph, args.question))
        return

    print("Sistema RAG listo. Escribe tu pregunta (o 'salir' para terminar).")
    while True:
        question = input("\nPregunta: ").strip()
        if question.lower() in {"salir", "exit", "quit"}:
            break
        if not question:
            continue
        print_result(ask(graph, question))


if __name__ == "__main__":
    main()
