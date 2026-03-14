# Diagnosis agent

import chromadb
from sentence_transformers import SentenceTransformer

def diagnose(symptoms: list[str]) -> list[str]:
    """
    Diagnoses possible diseases based on symptoms by querying the RAG vector database.

    Args:
        symptoms (list[str]): List of symptom strings extracted from user query.

    Returns:
        list[str]: Top 3 possible disease names based on similarity to stored disease descriptions.
    """
    if not symptoms:
        return []

    # Combine symptoms into a single query string
    query = " ".join(symptoms)

    # Load the embedding model
    model = SentenceTransformer('all-MiniLM-L6-v2')

    # Generate embedding for the query
    query_embedding = model.encode([query])[0].tolist()

    # Connect to ChromaDB
    client = chromadb.PersistentClient(path="./chroma_db")

    try:
        # Get the collection
        collection = client.get_collection("medical_rag")

        # Query for similar diseases
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=3
        )

        # Extract disease names from metadata
        diseases = [meta['name'] for meta in results['metadatas'][0]]

        return diseases

    except Exception as e:
        print(f"Error querying ChromaDB: {e}")
        return []