from fastapi import FastAPI

app = FastAPI(
    title="DocuMentor API",
    description="API para o assistente de documentação inteligente.",
    version="0.1.0",
)

@app.get("/", tags=["Root"])
def read_root():
    """
    Endpoint raiz para verificar se a API está no ar.
    """
    return {"status": "ok", "message": "Bem-vindo à DocuMentor API!"}