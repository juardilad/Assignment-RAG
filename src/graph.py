from typing import List, TypedDict

from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph

from src import config
from src.vectorstore import get_vectorstore

PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Eres un asistente que responde preguntas usando únicamente el contexto "
            "proporcionado. Si la respuesta no está en el contexto, indica que no "
            "tienes suficiente información para responder.",
        ),
        ("human", "Contexto:\n{context}\n\nPregunta: {question}"),
    ]
)


class RAGState(TypedDict):
    question: str
    context: List[Document]
    answer: str


def build_graph():
    vectorstore = get_vectorstore()
    llm = ChatOpenAI(model=config.LLM_MODEL_NAME, temperature=0)
    chain = PROMPT | llm

    def retrieve(state: RAGState) -> dict:
        results = vectorstore.similarity_search(state["question"], k=config.TOP_K)
        return {"context": results}

    def generate(state: RAGState) -> dict:
        context_text = "\n\n".join(doc.page_content for doc in state["context"])
        response = chain.invoke({"context": context_text, "question": state["question"]})
        return {"answer": response.content}

    graph_builder = StateGraph(RAGState)
    graph_builder.add_node("retrieve", retrieve)
    graph_builder.add_node("generate", generate)
    graph_builder.add_edge(START, "retrieve")
    graph_builder.add_edge("retrieve", "generate")
    graph_builder.add_edge("generate", END)

    return graph_builder.compile()
