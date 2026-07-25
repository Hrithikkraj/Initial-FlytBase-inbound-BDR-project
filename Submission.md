# Inbound BDR Hiring Hackathon
# miro link for ideations:
-"https://miro.com/app/board/uXjVH4S6wac=/?moveToWidget=3458764679122504294&cot=10"

## What I Built

I built a working AI-assisted inbound BDR workflow for FlytBase that takes a raw lead email, extracts structured lead details, qualifies the account, researches the company, creates a personalization angle, and generates a short outbound email through a simple browser UI connected to a FastAPI backend.

## Why This Solves The Brief

The brief asks for a system that can qualify, research, and route inbound leads automatically, similar to the workflow a human BDR would perform. This implementation maps to that brief by breaking the workflow into focused agents: lead parsing, qualification, company research, personalization, and email generation. The backend exposes the workflow through a single `/run` endpoint, and the frontend makes the system usable by allowing reviewers to paste a lead email and inspect the structured output.

The current implementation works as an end-to-end product surface: the frontend sends the lead email to the backend, the backend runs the agent pipeline, and the UI renders the result sections. The output quality depends on the configured Gemini and Tavily API keys, because research summarization, personalization, and email generation are powered by those external services.

## Architecture / Flow

Participant confirmation needed before this section is finalized:

- Should the workflow be described as ending at generated email only, or should it also include lead routing/handoff as an intended next step?
- Should qualification tier be the main routing decision point, or is the score itself the primary decision signal?
- Is the current `LeadParserAgent` intentionally mocked/static for the hackathon demo, or should the document describe it as a placeholder to be replaced with LLM-based parsing?

Draft flow based only on repository evidence:

```mermaid
flowchart TD
  A[Raw lead email in frontend] --> B[POST /run FastAPI endpoint]
  B --> C[Orchestrator]
  C --> D[LeadParserAgent]
  D --> E[QualificationAgent]
  E --> F[ResearchAgent]
  F --> G[PersonalizationAgent]
  G --> H[EmailAgent]
  H --> I[Structured response rendered in frontend]
```

The architecture follows a linear agent pipeline. The frontend collects a raw lead email and sends it to the FastAPI backend. The backend passes the email into the orchestrator, which runs each agent in sequence. The lead parser returns structured lead data, the qualification agent calculates fit, the research agent combines search results with LLM summarization, the personalization agent identifies messaging angles, and the email agent generates the final outbound email. The complete response is returned to the frontend and displayed in separate review sections.

## Evidence From The Codebase

Key backend files:

- `backend/app/main.py`
  - Defines the FastAPI app.
  - Adds CORS middleware.
  - Exposes `POST /run`.
  - Lazily initializes the orchestrator and returns the workflow output as JSON.

- `backend/app/orchestrator.py`
  - Coordinates the full agent workflow.
  - Runs lead parsing, qualification, research, personalization, and email generation in order.

- `backend/app/agents/lead_parser.py`
  - Produces structured lead information from the raw email input.

- `backend/app/agents/qualification.py`
  - Scores the account using company presence, industry fit, and employee count.
  - Assigns a tier and returns reasons.

- `backend/app/agents/research.py`
  - Uses search and LLM services to produce structured company research.

- `backend/app/agents/personalization.py`
  - Generates pain points, FlytBase value, and an email hook from research.

- `backend/app/agents/email.py`
  - Generates the final cold email subject and body.

- `backend/app/services/search.py`
  - Uses Tavily to collect company research signals.

- `backend/app/services/llm.py`
  - Uses Gemini to return structured JSON for research, personalization, and email generation.

- `backend/app/core/config.py`
  - Loads `GEMINI_API_KEY` and `TAVILY_API_KEY` from `backend/.env`.

Key frontend files:

- `frontend/index.html`
  - Provides the lead email workspace and result sections.

- `frontend/styles.css`
  - Defines the responsive dashboard-style UI.

- `frontend/app.js`
  - Sends the lead email to `/run`.
  - Handles loading, errors, and result rendering.

Repo-level artifact:

- `Submission.md`
  - Documents the final solution, evidence, architecture, and result status for reviewers.

Important implementation decision:

- The frontend is dependency-free HTML, CSS, and JavaScript instead of a framework app. This keeps the project simple to inspect and run, which fits the hackathon review context.

## Results

Participant input needed before this section is finalized:

- Did you run the backend with real `GEMINI_API_KEY` and `TAVILY_API_KEY` values?
- Do you have one real sample input email and output JSON/email that should be mentioned?
- Should the result be described as a demo-ready prototype, or as a fully working workflow with live API-backed research?

Current observable result from repository evidence:

The repository contains a complete UI-to-backend flow. A reviewer can open the frontend, paste or load a sample lead email, submit it to the backend `/run` endpoint, and inspect the returned lead, qualification, research, personalization, and email output. The frontend JavaScript syntax was checked with `node --check frontend/app.js`.

## Approach

1. Started from the brief: build an AI agent workflow that systematizes inbound BDR work.
2. Used the existing backend structure as the core system of record.
3. Preserved the agent-based design so each step of the BDR workflow is inspectable.
4. Added a simple frontend so reviewers can interact with the workflow without using curl or API tooling.
5. Kept the UI dependency-free to avoid unnecessary setup and make the project easy to review.

## Notes

This document intentionally avoids claiming unverified production results. The repository proves the implementation structure and UI integration exist, but final claims about live output quality should be based on an actual run with valid Gemini and Tavily credentials.
