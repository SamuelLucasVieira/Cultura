from fastapi import FastAPI
from schemas.requisicoes import RequisicaoRecomendacao, RespostaRecomendacao, Feedback
from models.regras import recomendar_cultura, carregar_regras_csv

app = FastAPI(title="API de Recomendação Agrícola")

@app.on_event("startup")
def startup_event():
    carregar_regras_csv()  # Carrega as regras do CSV na inicialização

@app.get("/status")
def status():
    return {"status": "online"}

@app.get("/culturas")
def listar_culturas():
    # Retorna as culturas do REGRAS carregadas
    from models.regras import REGRAS
    culturas = [r["cultura"] for r in REGRAS]
    return list(set(culturas))

@app.get("/solos")
def listar_solos():
    # Retorna os solos distintos
    from models.regras import REGRAS
    solos = set()
    for r in REGRAS:
        for s in r["solo"]:
            solos.add(s)
    return list(solos)

@app.post("/recomendar", response_model=RespostaRecomendacao)
def recomendar(dados: RequisicaoRecomendacao):
    cultura = recomendar_cultura(dados.temperatura, dados.umidade, dados.solo)
    return {"cultura_recomendada": cultura}

@app.post("/feedback")
def receber_feedback(feedback: Feedback):
    # Salvar ou processar o feedback (simulado aqui)
    return {"mensagem": "Feedback recebido", "dados": feedback}
