import csv
from pathlib import Path

REGRAS = []

def carregar_regras_csv():
    global REGRAS
    caminho_arquivo = Path(__file__).parent
    caminho_csv = (caminho_arquivo / "../docs/regras_culturas.csv").resolve()

    REGRAS = []
    with open(caminho_csv, mode='r', encoding='utf-8') as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            regra = {
                "cultura": linha['cultura'],
                "temperatura": (float(linha['temperatura_min']), float(linha['temperatura_max'])),
                "umidade": (float(linha['umidade_min']), float(linha['umidade_max'])),
                "solo": [s.strip().lower() for s in linha['solo'].split(';')]
            }
            REGRAS.append(regra)

def recomendar_cultura(temperatura, umidade, solo):
    solo = solo.lower()
    for regra in REGRAS:
        if (
            regra["temperatura"][0] <= temperatura <= regra["temperatura"][1] and
            regra["umidade"][0] <= umidade <= regra["umidade"][1] and
            solo in regra["solo"]
        ):
            return regra["cultura"]
    return "Nenhuma cultura recomendada"
