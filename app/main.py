from fastapi import FastAPI
from routes.document_routes import router

app = FastAPI(title="Enterprise Document Intelligence Platform")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Document Intelligence API Running"}