# Orchestrator agent for coordinating healthcare tasks

from . import symptom_agent, diagnosis_agent, risk_agent, treatment_agent

def orchestrate_healthcare_assessment(query: str) -> dict:
    """
    Orchestrates the healthcare assessment by calling all agents in sequence.

    Args:
        query (str): The user's health-related query.

    Returns:
        dict: A comprehensive assessment including symptoms, diseases, risk level, and treatments.
    """
    # Step 1: Extract symptoms from the query
    symptoms = symptom_agent.extract_symptoms(query)

    # Step 2: Diagnose possible diseases based on symptoms
    possible_diseases = diagnosis_agent.diagnose(symptoms)

    # Step 3: Assess risk level of symptoms
    risk_level = risk_agent.assess_risk(symptoms)

    # Step 4: Suggest treatments for possible diseases
    treatment_recommendations = treatment_agent.suggest_treatment(possible_diseases)

    # Compile the complete assessment
    assessment = {
        "user_query": query,
        "extracted_symptoms": symptoms,
        "possible_diseases": possible_diseases,
        "risk_level": risk_level,
        "treatment_recommendations": treatment_recommendations,
        "disclaimer": "This is an AI-assisted assessment. Please consult a healthcare professional for accurate diagnosis and treatment."
    }

    return assessment