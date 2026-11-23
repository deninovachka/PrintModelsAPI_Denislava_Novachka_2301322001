from fastapi import FastAPI

from app.routers import designers, categories, materials, print_models


app = FastAPI(
    title="PrintModelsAPI",
    description="REST API for managing 3D print models, designers, categories and materials.",
    version="1.0.0"
)


app.include_router(designers.router)
app.include_router(categories.router)
app.include_router(materials.router)
app.include_router(print_models.router)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to PrintModelsAPI!",
        "docs": "/docs"
    }