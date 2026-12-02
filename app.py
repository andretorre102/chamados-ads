from flask import Flask, request
from flasgger import Swagger, swag_from

app = Flask(__name__)
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "API para gerenciamento de chamados - Disciplina de Programação Web - UFCA",
        "version": "1.0.0"
    }
})

'''
VARIÁVEIS PARA SALVAR OS DADOS - TEMPORÁRIO
'''
chamados = []
proximo_id = 1

'''
Rotas da aplicação
'''

@app.get("/")
@swag_from("docs/inicio.yml")
def inicio():
    ''' Rota inicial da aplicação'''
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
@swag_from("docs/create_chamado.yml")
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
@swag_from("docs/get_chamados.yml")
def get_chamados():
    ''' Rota para obter todos os chamados'''
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
@swag_from("docs/get_chamado_by_id.yml")
def get_chamado_by_id(chamado_id):
    ''' Retorna o chamado que tem id == chamado_id '''
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
        
    return {"mensagem": "Chamado não encontrado"}, 404   

@app.put("/chamados/<int:chamado_id>")
@swag_from("docs/update_chamado.yml")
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
@swag_from("docs/delete_chamado.yml")
def delete_chamado(chamado_id):
    ''' Deleta o chamado que tem id == chamado_id '''
    # 1 - Localiza o chamado que o usuário/cliente quer excluir
    for i, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Remove o chamado da lista
            chamados.pop(i)
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404

    

