# Human Digital Twin Platform 🧬🤖

## Overview

The **Human Digital Twin Platform** is an advanced AI-powered preventive healthcare simulation system designed to create a comprehensive digital replica of a human patient. By integrating real-time physiological data, clinical knowledge, and predictive modeling, it offers personalized health insights, risk assessments, and simulation capabilities for medical professionals and researchers.

This platform bridges the gap between static health records and dynamic biological simulation, enabling "what-if" scenarios to optimize treatment plans and lifestyle interventions.

## Key Features

### 🧠 **AI & Intelligence**
- **Orchestration API**: Centralized control plane managing data flow between all services.
- **IRIL (Intelligence & Reasoning Interface Layer)**: Advanced AI reasoning engine for complex medical decision support.
- **Risk Assessment Engine**: Real-time evaluation of health risks based on vitals, history, and genetic factors.
- **Unified Interaction Engine**: Manages interactions between users (doctors/patients) and the digital twin.

### 🩺 **Clinical Simulation**
- **Biological Simulation**: Simulates physiological responses to various stimuli (medication, exercise, diet).
- **Simulation Mode**: Run hypothetical scenarios without affecting the live patient record.
- **Cohort Simulation**: Analyze population health trends and treatment efficacy.
- **Visual State Adapter**: Translates physiological state into visual representations for the 3D twin.

### 📊 **Data & Analytics**
- **Real-time Vitals Monitoring**: Ingests and displays live data streams (Simulated or Device).
- **Wearable Integration**: Seamless sync with devices like Google Fit, Apple Health, and Samsung Health.
- **EHR Integration**: Compatible with standard Electronic Health Records (FHIR/HL7).
- **Business Intelligence**: Dashboards for practice management and population health analytics.

### 💻 **User Interface**
- **Dashboard UI**: Modern, responsive web interface built with Next.js and Tailwind CSS.
- **Living UI**: Dynamic interface elements that respond to the twin's state.
- **Predictive UI**: Visualizes future health projections and potential outcomes.
- **Compliance & Reporting**: Automated generation of medical reports and compliance checks.

## Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: 
  - SQLite (Development)
  - PostgreSQL (Production)
  - MongoDB (Document Storage)
- **ORM**: SQLAlchemy (Async), Motor (MongoDB)
- **AI/ML**: Scikit-learn, TensorFlow/PyTorch (as needed for models)

### Frontend
- **Framework**: Next.js 14 (React)
- **Styling**: Tailwind CSS, PostCSS
- **State Management**: React Context / Hooks
- **Visualization**: Recharts, Three.js (for 3D models)

### DevOps & Infrastructure
- **Containerization**: Docker, Docker Compose
- **API Documentation**: OpenAPI (Swagger/Redoc)

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- npm or yarn
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-org/human-digital-twin.git
   cd human-digital-twin
   ```

2. **Backend Setup**
   ```bash
   # Navigate to the project root (where requirements.txt is located)
   cd human_digital_twin

   # Create a virtual environment (Recommended)
   python -m venv .venv
   # Activate it:
   # Windows: .venv\Scripts\activate
   # Mac/Linux: source .venv/bin/activate

   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Frontend Setup**
   ```bash
   cd dashboard-ui
   npm install
   ```

### Configuration

1. **Environment Variables**
   - Copy `.env.example` to `.env` in the root directory.
   - Configure your database connections, API keys, and other secrets.

   ```ini
   # Example .env subset
   DATABASE_URL=sqlite+aiosqlite:///./human_twin.db
   SECRET_KEY=your-secret-key
   API_DEBUG=True
   ```

### Running the Application

1. **Start the Backend API**
   ```bash
   # From the root directory (parent of human_digital_twin package)
   python -m uvicorn human_digital_twin.orchestration_api.main:app --reload --port 8000
   ```
   The API will be available at `http://localhost:8000`
   API Docs: `http://localhost:8000/docs`

2. **Start the Frontend Dashboard**
   ```bash
   cd human_digital_twin/dashboard-ui
   npm run dev
   ```
   The application will be available at `http://localhost:3000`

## Project Structure

```
e:\AI TWIN\human_digital_twin\
├── orchestration_api/       # Main API application entry point
├── dashboard-ui/            # Next.js Frontend application
├── shared/                  # Shared configurations, database, and utilities
├── biological_simulation/   # Biological simulation models
├── iril/                    # Intelligence & Reasoning Interface Layer
├── risk_prediction/         # Risk assessment models
├── simulation_orchestrator/ # Manages simulation workflows
├── wearable/                # Wearable device integration
└── ... (other service modules)
```

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct, and the process for submitting pull requests to us.

## License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.
