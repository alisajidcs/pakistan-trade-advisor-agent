from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import exports

app = FastAPI(
    title="Pakistan Exports LLM API",
    description="API to query information about Pakistan's exports using a Large Language Model.",
    version="1.0.0",
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.include_router(exports.router, prefix="/exports", tags=["exports"])


@app.get("/")
def read_root():
    return {"message": "Welcome to the Pakistan Exports LLM API"}
