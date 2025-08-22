from pydantic import BaseModel

class RequisicaoRecomendacao(BaseModel):
    temperatura: float
    umidade: float
    solo: str

class RespostaRecomendacao(BaseModel):
    cultura_recomendada: str

class Feedback(BaseModel):
    cultura: str
    aprovado: bool
    comentario: str = None
