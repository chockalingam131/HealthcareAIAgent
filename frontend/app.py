# Frontend application

import streamlit as st
import requests
import json

# Configure the page
st.set_page_config(
    page_title="Healthcare AI Assistant",
    page_icon="🏥",
    layout="wide"
)

# Backend API URL
BACKEND_URL = "https://healthcareaiagent.onrender.com"#http://localhost:8000"

def call_diagnosis_api(query: str) -> dict:
    """
    Calls the FastAPI backend diagnosis endpoint.

    Args:
        query (str): The user's symptom description.

    Returns:
        dict: The diagnosis response from the backend.
    """
    try:
        response = requests.post(
            f"{BACKEND_URL}/diagnose",
            json={"query": query},
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error connecting to backend: {str(e)}")
        return None

def display_assessment(assessment: dict):
    """
    Displays the healthcare assessment results in a user-friendly format.

    Args:
        assessment (dict): The assessment data from the backend.
    """
    st.success("Assessment Complete!")

    # Extracted Symptoms
    st.subheader("📋 Extracted Symptoms")
    if assessment.get("extracted_symptoms"):
        symptoms_text = ", ".join(assessment["extracted_symptoms"])
        st.write(f"**Symptoms identified:** {symptoms_text}")
    else:
        st.write("No specific symptoms were identified from your description.")

    # Risk Level
    st.subheader("⚠️ Risk Assessment")
    risk_level = assessment.get("risk_level", "unknown")
    if risk_level == "high":
        st.error(f"**High Risk** - Please seek immediate medical attention!")
    elif risk_level == "medium":
        st.warning(f"**Medium Risk** - Consider consulting a healthcare professional soon.")
    else:
        st.info(f"**Low Risk** - Monitor your symptoms and consult a doctor if they worsen.")

    # Possible Diseases
    st.subheader("🔍 Possible Conditions")
    diseases = assessment.get("possible_diseases", [])
    if diseases:
        for i, disease in enumerate(diseases, 1):
            st.write(f"{i}. {disease}")
    else:
        st.write("No specific conditions matched the symptoms.")

    # Treatment Recommendations
    st.subheader("💊 Treatment Recommendations")
    recommendations = assessment.get("treatment_recommendations", {})
    if recommendations:
        for disease, treatments in recommendations.items():
            st.write(f"**For {disease}:**")
            for treatment in treatments:
                st.write(f"• {treatment}")
            st.write("")  # Add spacing
    else:
        st.write("No specific treatment recommendations available.")

    # Disclaimer
    st.warning("**⚕️ Medical Disclaimer:** " + assessment.get("disclaimer", "This is AI-assisted information. Always consult qualified healthcare professionals for medical advice, diagnosis, and treatment."))

def main():
    """
    Main Streamlit application.
    """
    st.title("🏥 Healthcare AI Diagnosis Assistant")
    st.markdown("Describe your symptoms below and get an AI-assisted health assessment.")

    # User input
    st.subheader("Describe Your Symptoms")
    user_query = st.text_area(
        "Please describe your symptoms in detail:",
        height=100,
        placeholder="Example: I have a fever, cough, headache, and feel very tired..."
    )

    # Diagnosis button
    if st.button("🔍 Get Diagnosis", type="primary"):
        if not user_query.strip():
            st.error("Please enter a description of your symptoms.")
            return

        with st.spinner("Analyzing your symptoms..."):
            assessment = call_diagnosis_api(user_query)

        if assessment:
            display_assessment(assessment)
        else:
            st.error("Failed to get assessment. Please check if the backend is running.")

    # Instructions
    st.markdown("---")
    st.subheader("📖 How to Use")
    st.markdown("""
    1. **Describe your symptoms** in the text box above
    2. **Click "Get Diagnosis"** to analyze your symptoms
    3. **Review the assessment** including risk level and recommendations
    4. **Always consult a healthcare professional** for proper medical advice

    **Note:** Make sure the backend server is running on `http://localhost:8000`
    """)

if __name__ == "__main__":
    #main()