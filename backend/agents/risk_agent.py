# Risk assessment agent

def assess_risk(symptoms: list[str]) -> str:
    """
    Assesses the risk level of symptoms based on their severity.

    Args:
        symptoms (list[str]): List of symptom strings.

    Returns:
        str: Risk level - "low", "medium", or "high".
    """
    if not symptoms:
        return "low"

    # Convert symptoms to lowercase for case-insensitive matching
    symptoms_lower = [symptom.lower() for symptom in symptoms]

    # High-risk symptoms that require immediate attention
    high_risk_symptoms = [
        "chest pain", "shortness of breath", "severe pain", "unconsciousness",
        "difficulty breathing", "high fever", "severe headache", "confusion",
        "seizures", "loss of consciousness", "severe bleeding", "heart palpitations"
    ]

    # Medium-risk symptoms that need medical evaluation
    medium_risk_symptoms = [
        "fever", "persistent cough", "vomiting", "diarrhea", "rash",
        "joint pain", "muscle pain", "abdominal pain", "back pain",
        "neck pain", "ear pain", "sore throat", "runny nose",
        "fatigue", "dizziness", "nausea"
    ]

    # Check for high-risk symptoms first
    if any(symptom in high_risk_symptoms for symptom in symptoms_lower):
        return "high"

    # Check for medium-risk symptoms
    if any(symptom in medium_risk_symptoms for symptom in symptoms_lower):
        return "medium"

    # Default to low risk
    return "low"