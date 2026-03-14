# Vector store for RAG functionality

import json
import os
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

def load_disease_data(data_path: str) -> list[dict]:
    """
    Load disease data from a JSON file.

    Args:
        data_path (str): Path to the JSON file containing disease data.

    Returns:
        list[dict]: List of disease dictionaries with 'name' and 'description'.
    """
    with open(data_path, 'r') as f:
        data = json.load(f)
    return data

def create_embeddings(texts: list[str], model_name: str = 'all-MiniLM-L6-v2') -> list[list[float]]:
    """
    Create embeddings for a list of texts using SentenceTransformer.

    Args:
        texts (list[str]): List of text strings to embed.
        model_name (str): Name of the SentenceTransformer model to use.

    Returns:
        list[list[float]]: List of embedding vectors.
    """
    model = SentenceTransformer(model_name)
    embeddings = model.encode(texts)
    return embeddings.tolist()

def store_in_chromadb(diseases: list[dict], embeddings: list[list[float]], collection_name: str = 'medical_rag'):
    """
    Store disease data and embeddings in ChromaDB.

    Args:
        diseases (list[dict]): List of disease dictionaries.
        embeddings (list[list[float]]): Corresponding embeddings.
        collection_name (str): Name of the ChromaDB collection.
    """
    # Initialize ChromaDB client
    client = chromadb.PersistentClient(path="./chroma_db")

    # Create or get collection
    collection = client.get_or_create_collection(name=collection_name)

    # Prepare data for ChromaDB
    ids = [f"disease_{i}" for i in range(len(diseases))]
    documents = [disease['description'] for disease in diseases]
    metadatas = [{'name': disease['name']} for disease in diseases]

    # Add to collection
    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Stored {len(diseases)} diseases in ChromaDB collection '{collection_name}'")

if __name__ == "__main__":
    # Path to disease data
    data_path = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'diseases.json')

    # Load disease data
    diseases = load_disease_data(data_path)

    # Extract descriptions for embedding
    descriptions = [disease['description'] for disease in diseases]

    # Create embeddings
    embeddings = create_embeddings(descriptions)

    # Store in ChromaDB
    store_in_chromadb(diseases, embeddings)