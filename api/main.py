from fastapi import FastAPI
from api.routes.upload_routes import router as upload_router
from api.routes.qa_routes import (
    router as qa_router
)
from api.routes.reprocess_routes import (
    router as reprocess_router
)

app = FastAPI(
    title="ESG News Processing Platform"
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
        "message": "ESG Platform Running"
    }