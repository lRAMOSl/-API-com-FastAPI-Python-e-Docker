from fastapi import FastAPI
from app import models
from app.database import engine
from app.routes import router
from fastapi_pagination import add_pagination

# Cria tabelas
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Atletas",
    version="1.0.0"
)

app.include_router(router)
add_pagination(app)

@app.get("/")
def root():
    return {"msg": "API Atletas rodando 🚀"}
