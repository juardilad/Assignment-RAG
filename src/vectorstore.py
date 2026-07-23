from langchain_huggingface import HuggingFaceEmbeddings
from langchain_postgres import PGVector

from src import config


def get_embeddings() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL_NAME)


def get_vectorstore() -> PGVector:
    return PGVector(
        embeddings=get_embeddings(),
        collection_name=config.COLLECTION_NAME,
        connection=config.DATABASE_URL,
        use_jsonb=True,
    )
