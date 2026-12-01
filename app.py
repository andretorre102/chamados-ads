from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)

'''
VARIÁVEIS PARA SALVAR OS DADOS - TEMPORÁRIO
'''
chamados = []
proximo_id = 1

'''
Rotas da aplicação
'''

@app.get("/")
def inicio():
    ''' Rota inicial da aplicação'''
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    ''' Salva o chamado'''
    global chamados
    global proximo_id

    chamado = request.json
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"
    chamados.append(chamado)
    proximo_id += 1
    return chamado, 201

@app.get("/chamados")
def get_chamados():
    ''' Rota para obter todos os chamados'''
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    ''' Retorna o chamado que tem id == chamado_id '''
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
        
    return {"mensagem": "Chamado não encontrado"}, 404   

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    ''' Edita o chamado que tem id == chamado_id '''
    # 1 - Localiza o chamado que tem id == chamado_id
    for i, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Obtem os dados do cliente
            dados = request.get_json()

            # 3 - Atualiza os dados do chamado
            dados["id"] = chamado_id
            chamados[i] = dados

            # 4 - Retorna os dados editados
            return {
                "mensagem": "Chamado editado com sucesso",
                "chamado": dados
            }, 200
    
    return {"mensagem": "Chamado não encontrado"}, 404

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    ''' Deleta o chamado que tem id == chamado_id '''
    # 1 - Localiza o chamado que o usuário/cliente quer excluir
    for i, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Remove o chamado da lista
            chamados.pop(i)
            return {"mensagem": "Chamado deletado com sucesso"
            }, 200

    return {"mensagem": "Chamado não encontrado"}, 404

    

