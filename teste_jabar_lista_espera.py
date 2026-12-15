"""
Teste isolado: envia os dois jabares da lista de espera do curso (texto de
segunda e de quinta, com imagem) SOMENTE para o numero pessoal, nunca para o
grupo.

Em vez de duplicar os textos, le a celula real do notebook de producao e
executa ela duas vezes (dia_semana = Monday e Thursday) com o destino
trocado pelo NUMERO_PESSOAL. Assim o que chega no seu WhatsApp e exatamente
o que o grupo vai receber. Nao grava em planilha nenhuma.
"""
import json
import os
import textwrap
import time

import requests

NOTEBOOK = "Webscraping_Whats_Milhas_New_Version.ipynb"
MARCADOR = '# Jabar Curso "Viaje com Milhas em 10 Dias"'

instance_id = os.environ["INSTANCE_ID"]
api_key = os.environ["API_KEY"]
numero_pessoal = os.environ["NUMERO_PESSOAL"].strip()

with open(NOTEBOOK, encoding="utf-8") as f:
    nb = json.load(f)

codigo = next(
    "".join(c["source"]) for c in nb["cells"]
    if c["cell_type"] == "code" and "".join(c["source"]).startswith(MARCADOR)
)

for dia in ("Monday", "Thursday"):
    print(f"--- Enviando teste ({dia}) para o numero pessoal ---")
    ambiente = {
        "numero_envio_hoje": 3,
        "dia_semana": dia,
        "id_grupo_envio": numero_pessoal,  # destino trocado: numero pessoal, nao o grupo
        "url": f"https://api.zapperapi.com/{instance_id}/messages/text",
        "url_media": f"https://api.zapperapi.com/{instance_id}/messages/media",
        "headers": {"X-Api-Key": api_key, "Content-Type": "application/json"},
        "envio_atual_ok": True,
        "requests": requests,
        "textwrap": textwrap,
        "time": type("T", (), {"sleep": staticmethod(lambda s: None)}),  # sem espera de 60s
    }
    exec(codigo, ambiente)
    print("envio_atual_ok =", ambiente["envio_atual_ok"])
    time.sleep(5)
