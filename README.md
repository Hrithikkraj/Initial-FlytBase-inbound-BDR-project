# Inbound BDR Assistant

A lightweight AI-assisted inbound BDR workflow for FlytBase. The app takes a raw lead email, extracts structured lead data, scores qualification, researches the company, generates personalization angles, and drafts an outbound email.

## What it does

- Accepts a pasted lead email from the frontend.
- Sends the email to a FastAPI backend via `POST /run`.
- Runs a linear workflow across lead parsing, qualification, research, personalization, and email generation.
- Returns structured output that is rendered in polished UI cards.

## How it works

The backend exposes a single orchestration endpoint and runs the workflow in sequence:

1. `LeadParserAgent` extracts structured lead details from the raw email.
2. `QualificationAgent` scores fit and assigns a tier.
3. `ResearchAgent` gathers company context using search plus LLM summarization.
4. `PersonalizationAgent` turns the research into pain points and messaging angles.
5. `EmailAgent` produces the final outreach email.

The React frontend posts the email text to the backend and displays the returned objects in a modern two-column layout with styled cards, badges, and content blocks.

## Project structure

- `backend/app/main.py` - FastAPI app, CORS setup, and `/run` route.
- `backend/app/orchestrator.py` - coordinates the end-to-end workflow.
- `backend/app/agents/` - lead parsing, qualification, research, personalization, and email generation logic.
- `backend/app/services/` - LLM and search helpers used by the agents.
- `frontend/src/App.jsx` - React UI, form handling, loading state, and result rendering.
- `frontend/src/App.css` - the current visual system for the page.
- `frontend/src/index.css` - global page styling and background treatment.

## Frontend experience

The frontend is designed as a clean review surface:

- a large hero section that explains the assistant
- a left-side input panel for pasting the lead email
- a right-side results area for each workflow stage
- vibrant cards, accent bars, pills, and structured definition lists for readability
- responsive behavior for smaller screens

## Backend flow

The backend is intentionally simple: a single request comes in, the orchestrator runs the agent chain, and the full result is returned as JSON.

```mermaid
flowchart TD
  A[Lead email pasted in frontend] --> B[POST /run]
  B --> C[Orchestrator]
  C --> D[LeadParserAgent]
  D --> E[QualificationAgent]
  E --> F[ResearchAgent]
  F --> G[PersonalizationAgent]
  G --> H[EmailAgent]
  H --> I[Structured response rendered in React UI]
```

## Configuration

The backend expects API keys in `backend/.env`:

- `GEMINI_API_KEY`
- `TAVILY_API_KEY`

These keys power the research, personalization, and email generation steps.

For a live deployment, set the frontend API host with `VITE_API_URL` in a local `frontend/.env` file. Example:

```bash
VITE_API_URL=https://your-backend-host.example.com
```

## Notes

- The frontend is built with React + Vite and uses Axios to call the backend.
- The UI was styled to present structured AI output in a clean, visual format rather than raw JSON.
- `Submission.md` contains the longer hackathon write-up draft for final submission packaging.

## Live link setup

To publish the project:

1. Deploy the FastAPI backend to a public host.
2. Add `GEMINI_API_KEY` and `TAVILY_API_KEY` to that host's environment settings.
3. Deploy the frontend to a static host.
4. Set `VITE_API_URL` in the frontend host to the backend URL.
5. Rebuild the frontend so it points to the live API instead of localhost.

## Getting started

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Backend:

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

Then open the frontend, paste a lead email, and generate the workflow output.
