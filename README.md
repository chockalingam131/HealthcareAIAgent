# Healthcare AI Multi-Agent Diagnosis Assistant

A comprehensive AI-powered healthcare diagnosis assistant that uses multiple specialized agents to provide symptom analysis, disease diagnosis, risk assessment, and treatment recommendations.

## 🏗️ Architecture

The system is built with a multi-agent architecture consisting of:

### Backend Components
- **Symptom Agent** (`backend/agents/symptom_agent.py`): Extracts symptoms from user queries using keyword matching
- **Diagnosis Agent** (`backend/agents/diagnosis_agent.py`): Matches symptoms with diseases using RAG (Retrieval-Augmented Generation) and ChromaDB vector search
- **Risk Agent** (`backend/agents/risk_agent.py`): Evaluates symptom severity and assigns risk levels (low/medium/high)
- **Treatment Agent** (`backend/agents/treatment_agent.py`): Provides medical test recommendations and treatment suggestions
- **Orchestrator** (`backend/agents/orchestrator.py`): Coordinates all agents in sequence for comprehensive assessments

### RAG System
- **Vector Store** (`backend/rag/vector_store.py`): Loads disease data, creates embeddings using SentenceTransformer, and stores in ChromaDB
- **Disease Database** (`data/diseases.json`): JSON file containing disease information for the knowledge base

### API Layer
- **FastAPI Backend** (`backend/main.py`): RESTful API with `/diagnose` endpoint for healthcare assessments

### Frontend
- **Streamlit UI** (`frontend/app.py`): User-friendly web interface for symptom input and result display

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd healthcare-ai-agent
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # or
   source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Populate the vector database**
   ```bash
   python backend/rag/vector_store.py
   ```
   This creates embeddings for disease data and stores them in ChromaDB.

### Running the Application

1. **Start the FastAPI backend**
   ```bash
   python backend/main.py
   # or
   uvicorn backend.main:app --reload
   ```
   The API will be available at `http://localhost:8000`

2. **Start the Streamlit frontend** (in a new terminal)
   ```bash
   streamlit run frontend/app.py
   ```
   The UI will open in your default browser.

## 📖 Usage

1. Open the Streamlit application in your browser
2. Enter a detailed description of your symptoms in the text area
3. Click "Get Diagnosis" to receive an AI-assisted assessment
4. Review the results including:
   - Extracted symptoms
   - Risk level assessment
   - Possible conditions
   - Treatment recommendations

### API Usage

You can also interact with the backend directly:

```bash
curl -X POST "http://localhost:8000/diagnose" \
     -H "Content-Type: application/json" \
     -d '{"query": "I have a fever, cough, and headache"}'
```

## 🔧 Configuration

- **Backend URL**: Modify `BACKEND_URL` in `frontend/app.py` if running on a different host/port
- **Disease Data**: Add more diseases to `data/diseases.json` to expand the knowledge base
- **Embeddings**: The system uses `all-MiniLM-L6-v2` model. Change in `vector_store.py` for different models
- **Risk Thresholds**: Adjust symptom classifications in `risk_agent.py`

## ⚠️ Medical Disclaimer

**This is an AI-assisted diagnostic tool for educational and informational purposes only.** It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for medical concerns. The system provides general information based on common symptoms and should not be used for emergency situations.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🛠️ Technologies Used

- **Backend**: Python, FastAPI, ChromaDB, SentenceTransformers
- **Frontend**: Streamlit
- **AI/ML**: SentenceTransformers for embeddings, ChromaDB for vector search
- **Data**: JSON-based disease knowledge base

## 📞 Support

For questions or issues, please open an issue on GitHub or contact the development team.