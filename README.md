### Estudiante: Juan David Ardila Diaz. CC:1034778286. Trabajo Individual

# Sistema RAG con LangChain, LangGraph y PGVector
## Descripción

Este proyecto implementa un sistema **RAG (Retrieval-Augmented Generation)** capaz de responder preguntas a partir de documentos propios.

Los documentos se convierten en embeddings utilizando un modelo de HuggingFace y se almacenan en una base de datos PostgreSQL con la extensión **pgvector**. Cuando el usuario realiza una pregunta, el sistema busca los fragmentos más relevantes y los envía junto con la consulta a un modelo GPT de OpenAI para generar una respuesta basada en ese contexto.

El flujo del sistema es:

```
Documentos
    ↓
Embeddings
    ↓
PGVector
    ↓
Pregunta
    ↓
Búsqueda por similitud
    ↓
GPT
    ↓
Respuesta + Fuentes
```

---

## Tecnologías

- LangChain
- LangGraph
- PostgreSQL + PGVector
- HuggingFace Sentence Transformers
- OpenAI GPT
- Docker

---

## Estructura del proyecto

```
.
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── data/
│   └── politica_vacaciones.txt
└── src/
    ├── config.py
    ├── vectorstore.py
    ├── ingest.py
    ├── graph.py
    └── query.py
```

---

## Requisitos

- Python 3.10+
- Docker y Docker Compose
- API Key de OpenAI

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd <carpeta-del-repositorio>
```

### 2. Crear un entorno virtual

```bash
python -m venv venv
```

Linux / macOS

```bash
source venv/bin/activate
```

Windows

```powershell
venv\Scripts\Activate.ps1
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Copiar el archivo de ejemplo.

Linux:

```bash
cp .env.example .env
```

Windows:

```powershell
copy .env.example .env
```

Editar el archivo `.env`.

```env
OPENAI_API_KEY=sk-tu-api-key

DATABASE_URL=postgresql+psycopg://raguser:ragpass@localhost:5432/ragdb

COLLECTION_NAME=rag_documents

EMBEDDING_MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2

LLM_MODEL_NAME=gpt-4o-mini

CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K=4
```

### 5. Levantar PGVector

```bash
docker compose up -d
```

Verificar que el contenedor esté ejecutándose.

```bash
docker compose ps
```

---

## Ingerir documentos

Procesar un archivo.

```bash
python -m src.ingest data/politica_vacaciones.txt
```

O una carpeta completa.

```bash
python -m src.ingest data/
```

---

## Realizar consultas

Consulta directa.

```bash
python -m src.query "¿Cuántos días de vacaciones tiene un empleado?"
```

Modo interactivo.

```bash
python -m src.query
```

---

## Detener la base de datos

```bash
docker compose down
```

Eliminar también la información almacenada.

```bash
docker compose down -v
```

---

## Notas

- Los embeddings se generan localmente con Sentence Transformers.
- La primera ejecución descargará automáticamente el modelo de embeddings.
- Si cambias el modelo de embeddings, debes volver a ejecutar la ingesta.
- Puedes modificar el modelo de OpenAI y otros parámetros desde el archivo `.env`.