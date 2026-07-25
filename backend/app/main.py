from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
import traceback

from app.orchestrator import Orchestrator
from app.schemas.request import RunRequest

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Instantiate lazily to avoid crashing the app at import time
orchestrator = None


@app.post("/run")
def run(request: RunRequest):
    global orchestrator
    try:
        if orchestrator is None:
            orchestrator = Orchestrator()

        result = orchestrator.run(request.email)
        return JSONResponse(content=jsonable_encoder(result))

    except Exception as e:
        tb = traceback.format_exc()
        return JSONResponse(status_code=500, content={"error": str(e), "traceback": tb})