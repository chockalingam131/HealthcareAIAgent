# Treatment recommendation agent

def suggest_treatment(possible_diseases: list[str]) -> dict[str, list[str]]:
    """
    Suggests medical tests and next steps for possible diseases.

    Args:
        possible_diseases (list[str]): List of possible disease names.

    Returns:
        dict[str, list[str]]: Dictionary mapping each disease to a list of treatment recommendations.
    """
    # Predefined treatment recommendations for common diseases
    treatment_database = {
        "Influenza (Flu)": [
            "Rest and stay hydrated",
            "Take over-the-counter pain relievers like acetaminophen or ibuprofen",
            "Consider antiviral medications like oseltamivir if prescribed by a doctor",
            "Get tested for flu if symptoms persist",
            "Isolate to prevent spreading to others"
        ],
        "Common Cold": [
            "Rest and drink plenty of fluids",
            "Use over-the-counter decongestants or pain relievers",
            "Use saline nasal sprays or drops",
            "Avoid antibiotics as colds are viral",
            "Seek medical attention if symptoms worsen or last more than 10 days"
        ],
        "COVID-19": [
            "Get tested for COVID-19 immediately",
            "Isolate for at least 10 days from symptom onset",
            "Monitor symptoms closely",
            "Seek medical attention if experiencing difficulty breathing or chest pain",
            "Follow local health guidelines for vaccination and treatment options"
        ],
        "Pneumonia": [
            "Seek immediate medical attention",
            "May require antibiotics or antiviral medications",
            "Rest and stay hydrated",
            "Use oxygen therapy if needed",
            "Get chest X-ray or other diagnostic tests"
        ],
        "Bronchitis": [
            "Rest and drink plenty of fluids",
            "Use over-the-counter cough suppressants or expectorants",
            "Use a humidifier to ease breathing",
            "Avoid irritants like smoke",
            "See a doctor if cough persists more than 3 weeks or if you have high fever"
        ]
    }

    recommendations = {}
    for disease in possible_diseases:
        if disease in treatment_database:
            recommendations[disease] = treatment_database[disease]
        else:
            recommendations[disease] = [
                "Consult a healthcare professional for personalized advice",
                "Consider getting appropriate diagnostic tests",
                "Follow general health guidelines: rest, hydration, and symptom management"
            ]

    return recommendations