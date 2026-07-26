print("******** USING MY MAIN.PY ********")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

from app.orchestrator import Orchestrator
from app.core.config import FRONTEND_ORIGIN
from app.schemas.request import RunRequest

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = Orchestrator()


@app.on_event("startup")
async def startup():
    print("\nAPI Docs: http://127.0.0.1:8000/docs\n")


@app.get("/")
def root():
    return {"status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/run")
def run(request: RunRequest):
    return orchestrator.run(request.email)

print("Registered Routes:")
for route in app.routes:
    print(route.path)