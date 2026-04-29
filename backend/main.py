from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="KnowledgeMind")

app.include_router(router)

@app.get("/")
def root():
    return {"msg": "KnowledgeMind is running"}
