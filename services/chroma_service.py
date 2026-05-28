import chromadb
import uuid

from config import (

    CHROMA_DB_PATH,

    CHROMA_COLLECTION
)

from services.embedding_service import (
    generate_embedding
)

# =========================================
# CHROMADB CLIENT
# =========================================

client = chromadb.PersistentClient(
    path=CHROMA_DB_PATH
)

collection = client.get_or_create_collection(
    name=CHROMA_COLLECTION
)

# =========================================
# STORE CHUNKS
# =========================================

def store_chunks(chunks):

    """
    Store repository chunks into ChromaDB
    """

    ids = []
    embeddings = []
    documents = []
    metadatas = []

    for chunk in chunks:

        chunk_id = str(uuid.uuid4())

        embedding = generate_embedding(
            chunk["content"]
        )

        ids.append(chunk_id)

        embeddings.append(embedding)

        documents.append(chunk["content"])

        metadatas.append({

            "path": chunk["path"]
        })

    if ids:

        collection.add(

            ids=ids,

            embeddings=embeddings,

            documents=documents,

            metadatas=metadatas
        )

        print(f"\nStored {len(ids)} chunks in ChromaDB")

# =========================================
# RETRIEVE CONTEXT
# =========================================

def retrieve_context(query, top_k=5):

    """
    Retrieve relevant repository context
    """

    query_embedding = generate_embedding(
        query
    )

    results = collection.query(

        query_embeddings=[query_embedding],

        n_results=top_k
    )

    return results["documents"][0]