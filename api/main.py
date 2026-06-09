from fastapi import FastAPI
from api.routes.upload_routes import router as upload_router
from api.routes.qa_routes import (
    router as qa_router
)
from api.routes.reprocess_routes import (
    router as reprocess_router
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="ESG News Processing Platform"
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

app.include_router(
    qa_router,
    tags=["QA"]
)

app.include_router(
    reprocess_router,
    tags=["Admin"]
)

@app.get("/")
def home():

    return {
        "message": "CORS TEST 123"
    }