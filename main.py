import os
from dotenv import load_dotenv

load_dotenv()   # ✅ Ensure environment variables load before routers


from dotenv import load_dotenv
load_dotenv()

import sys
import os

# Ensure project root is on sys.path so imports like `api.services.xxx` work reliably
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Import routers
from api.clause_analyzer import router
from api.conversation import router as conversation_router

app = FastAPI(
    title="Harmful Clause Detection API",
    description="An API to detect harmful clauses in documents using a language model.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")
app.include_router(conversation_router, prefix="/api")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve index.html at root
@app.get("/")
async def read_root():
    return FileResponse("static/index.html")


if __name__ == "__main__":
    # When running directly, use uvicorn programmatically for portability
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
