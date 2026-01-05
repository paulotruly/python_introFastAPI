import banco
from fastapi import FastAPI

app = FastAPI()

@app.get("/", tags=["Início"])
def home():
    return {"mensagem": "Olá, FastAPI!"}

@app.get("/produtos", tags=["Produtos"])
def get_produtos():
    return banco.banco_de_dados

@app.post("/produtos", tags=["Produtos"])
def adicionar_produto(id: int, nome: str, preco: float, quantidade: int):
    novo_item = {"id": id, "nome": nome, "preco": preco, "quantidade": quantidade}  
    banco.banco_de_dados.append(novo_item)
    return {"mensagem": "Produto registrado com sucesso!", "item": novo_item}

