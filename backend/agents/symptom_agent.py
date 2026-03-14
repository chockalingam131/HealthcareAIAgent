# Symptom analysis agent

def extract_symptoms(query: str) -> list[str]:
    """
    Extracts symptoms from a user query.

    Args:
        query (str): The user's input query describing their symptoms.

    Returns:
        list[str]: A list of extracted symptoms found in the query.
    """
    # List of common symptoms to check for
    common_symptoms = [
        "headache", "fever", "cough", "nausea", "fatigue", "pain", "dizziness",
        "sore throat", "runny nose", "chest pain", "shortness of breath",
        "vomiting", "diarrhea", "rash", "joint pain", "muscle pain",
        "abdominal pain", "back pain", "neck pain", "ear pain"
    ]

    # Convert query to lowercase for case-insensitive matching
    query_lower = query.lower()

    # Find symptoms that appear in the query
    extracted_symptoms = [symptom for symptom in common_symptoms if symptom in query_lower]

    return extracted_symptoms