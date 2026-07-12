# AI-First CRM HCP Module – Log Interaction Screen

## Overview

This project is an AI-powered Healthcare Professional (HCP) Customer Relationship Management (CRM) module designed for pharmaceutical field representatives.

The application allows users to log HCP interactions using either:

- Structured Form
- AI-powered Conversational Chat

The AI extracts important information from free-text meeting notes using LangGraph and the Groq LLM, allowing field representatives to quickly create structured CRM records.

---

## Features

### Structured Form

- Log HCP interaction manually
- Doctor Name
- Hospital
- Speciality
- Interaction Type
- Products
- Discussion Notes
- Follow-up Date

### AI Chat

Users can paste meeting notes such as:

```
Met Dr. Rajesh Sharma today at Apollo Hospital.

Discussed Ozempic.

Doctor requested pricing information.

Follow up next Tuesday.
```

The AI automatically extracts:

- Doctor Name
- Hospital
- Product
- Summary
- Follow-up information

Users can review the extracted data before saving it to the CRM.

---

## LangGraph Agent

The application uses LangGraph as the orchestration layer.

Workflow:

```
User Input
      │
      ▼
 LangGraph StateGraph
      │
      ▼
 Intent Detection
      │
      ▼
 Tool Selection
      │
      ▼
 Groq LLM
      │
      ▼
 Structured Response
      │
      ▼
 PostgreSQL Database
```

---

## LangGraph Tools

The LangGraph agent supports the following tools:

### 1. Log Interaction

Extracts structured HCP interaction details from free-text meeting notes using Groq.

### 2. Edit Interaction

Updates previously logged CRM interaction records.

### 3. Search Interaction History

Searches existing HCP interactions by doctor or hospital.

### 4. Summarize Interaction

Generates concise summaries of previous interactions.

### 5. Follow-up Suggestions

Uses the LLM to generate intelligent follow-up recommendations for field representatives.

---

## Tech Stack

### Frontend

- React
- Redux
- Vite
- Google Inter Font

### Backend

- FastAPI
- Python

### AI

- LangGraph
- Groq
- Llama3 (or current Groq-supported model)

### Database

- PostgreSQL (Neon)

### ORM

- SQLAlchemy

---

## Project Structure

```
ai-crm-hcp/

├── backend/
│   ├── app/
│   │   ├── agent.py
│   │   ├── crud.py
│   │   ├── database.py
│   │   ├── langgraph.py
│   │   ├── models.py
│   │   ├── routes.py
│   │   ├── schemas.py
│   │   ├── tools.py
│   │   └── main.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## Environment Variables

Create a `.env` file inside the backend directory.

```
DATABASE_URL=your_neon_database_url
GROQ_API_KEY=your_groq_api_key
```

---

## Installation

### Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend runs on:

```
http://localhost:8000
```

Swagger API:

```
http://localhost:8000/docs
```

---

### Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend runs on:

```
http://localhost:5173
```

---

## API Endpoints

### Health Check

```
GET /health
```

### AI Extraction

```
POST /chat
```

### Create Interaction

```
POST /interactions
```

### Get All Interactions

```
GET /interactions
```

### Edit Interaction

```
PUT /interactions/{id}
```

---

## Database

PostgreSQL hosted on Neon.

Interaction records are stored using SQLAlchemy ORM.

---

## Future Improvements

- Automatic follow-up date parsing
- Voice-based interaction logging
- Calendar integration
- Multi-HCP interaction support
- Dashboard and analytics
- Authentication & role-based access

---

## Demo Workflow

1. Open React application
2. Enter meeting notes
3. Click **Extract with AI**
4. Review extracted information
5. Click **Confirm & Save**
6. Record is stored in PostgreSQL
7. View interaction history

---

## Author

Jyoti
