import argparse
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src import config
from src.vectorstore import get_vectorstore

LOADERS = {
    ".pdf": PyPDFLoader,
    ".txt": TextLoader,
    ".md": TextLoader,
}


def load_documents(path: Path):
    documents = []
    files = [path] if path.is_file() else sorted(path.rglob("*"))
    for file in files:
        if not file.is_file():
            continue
        loader_cls = LOADERS.get(file.suffix.lower())
        if loader_cls is None:
            continue
        documents.extend(loader_cls(str(file)).load())
    return documents


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingesta de documentos en PGVector")
    parser.add_argument("path", type=str, help="Ruta a un archivo o carpeta con documentos (.pdf, .txt, .md)")
    args = parser.parse_args()

    source_path = Path(args.path)
    documents = load_documents(source_path)
    if not documents:
        print(f"No se encontraron documentos soportados en: {source_path}")
        return

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
    )
    chunks = splitter.split_documents(documents)

    vectorstore = get_vectorstore()
    ids = vectorstore.add_documents(chunks)

    print(f"Documentos cargados: {len(documents)}")
    print(f"Fragmentos generados: {len(chunks)}")
    print(f"Fragmentos almacenados: {len(ids)}")
    print(f"Colección de destino: '{config.COLLECTION_NAME}'")


if __name__ == "__main__":
    main()
