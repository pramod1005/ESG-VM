from fastapi import FastAPI
from api.routes.upload_routes import router as upload_router
from fastapi.middleware.cors import CORSMiddleware
from api.routes.prompt_routes import (
    router as prompt_router
)


app = FastAPI(
    title="ESG News Processing Platform"
)

app.include_router(
    prompt_router,
    tags=["Prompt"]
)

app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)

app.include_router(
    upload_router,
    tags=["Upload"]
)

@app.get("/")
def home():

    return {
        "message": "CORS TEST 123"
    }