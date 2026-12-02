# chamados-ads - API de Gerenciamento de Chamados

## Estudante

- **André Felipe Silva Torres** ([Perfil do GitHub](https://github.com/andretorre102))
- **Matrícula**: 2025012328

Projeto desenvolvido de forma incremental para a disciplina de **Programação Web** do curso de **Análise e Desenvolvimento de Sistemas (ADS)** da **Universidade Federal do Cariri (UFCA)**, ministrada pelo professor Jayr Pereira.

O objetivo do projeto é construir uma **API RESTful em Python** para gerenciamento de chamados de suporte técnico (estilo helpdesk), permitindo a abertura, acompanhamento, atribuição e resolução de solicitações de atendimento.

A cada semana da disciplina, iremos incrementar o projeto, com a criação de novas rotas, a geração de interface web com o uso do [Flasgger](https://github.com/flasgger/flasgger) para testar os endpoints e ajudar na elaboração da documentação, especificamente da forma como se segue:

#### Semana 1: ✅
Criar API em Python com GET /, repositório GitHub e README.md (Prazo: 23/11/2026).

> **Status da Entrega**: **Etapa 1 (Configuração Inicial)**  
> Estruturou-se o ambiente de desenvolvimento, o gerenciador de dependências e pacotes moderno, com o uso do (`uv`), bem como a rota inicial de verificação de status com Flask.  
> Por fim, com a criação do arquivo `uv.lock`, procedemos ao versionamento do repositório usando Git, geração da tag `semana-01` e sua respectiva atualização junto ao GitHub.

#### Semana 2:  ✅
Implementar cadastro, listagem e consulta por ID de chamados em memória (Prazo: 30/11/2026).
> **Status da Entrega**: **Etapa 2 (Implementação de rotas)**  
> Na etapa, a API foi expandida com a implementação de rotas para cadastro de chamadas ```POST /chamados``` que gera ID, status: "aberto" retorna HTTP 201.
> A listagem de chamadas foi realizada com o uso do decorador ```GET /chamados```, que retorna uma lista, ou lista vazia (quando vazio) e HTTP 200.
> Para consulta por ID de chamado, usou-se o decorador ```GET /chamados/<id>``` retornando HTTP 200 (se existe) e HTTP 404 (se não existe).
> O armazenamento é em memória, permitindo múltiplos chamados.

#### Semana 3:  ✅
Completar o CRUD em memória e conferir respostas HTTP (Prazo: 07/12/2026).
> **Status da Entrega**: **Etapa 2 (Implementação de rotas)**  
> Na etapa, a API foi expandida com a implementação de mais duas rotas, que se somam às rotas construídas na etapa anterior. São elas:
> ```PUT /chamados/<id>``` que atualiza/edita um chamado existente, retornando o código HTTP 200 quando tem sucesso; e a rota ```DELETE /chamados/<id>```, que remove um chamado existente, retornando código HTTP 204 (no content) em caso de sucesso.
> Com isso, chega-se ao CRUD completo: CREATE - rota ```POST```; READ - rotas ```GET```; UPDATE - rota ```PUT``` e DELETE - rota ```DELETE```.
> Além disso, foi construída a documentação da API com o uso do **Flasgger (Swagger 2.0 / OpenAPI)**. Para cada rota criada, se construiu um arquivo .yml, todos eles arquivados na pasta ```docs/``` e que são chamados pela função ```@swag_from```.
> Com isso, é gerado o Contrato Único ```/apispec_1.json```, ou seja, todos os arquivos .yml são fundidos em um único arquivo json, o qual é renderizado pelo navegador em ```localhost:5000/apidocs```.

#### Semana 4: 
Implementar CRUD persistido em SQLite e atualizar instruções de execução (Prazo: 14/12/2026).

#### Semana 5: 
Validar entradas e padronizar erros de dados inválidos e chamado inexistente (Prazo: 18/01/2027).

#### Semana 6: 
Implementar busca por título, filtros e paginação simples (Prazo: 25/01/2027).

#### Semana 7: 
Adicionar testes dos principais fluxos e concluir documentação da API (Prazo: primeiro dia da Semana 8).

#### Semana 8: 
Entregar API em Python, SQLite, filtros, validações, testes e README.md (30/01/2027).

---

## Tecnologias Utilizadas

- **Linguagem**: [Python](https://www.python.org/) (versão `>= 3.14`)
- **Framework Web**: [Flask](https://flask.palletsprojects.com/)
- **Gerenciador de Pacotes e Ambientes**: [uv](https://docs.astral.sh/uv/)
- **Controle de Versão**: Git e GitHub

---

## Como Executar o Projeto

### Pré-requisitos

É necessário ter o gerenciador `uv` instalado. Caso ainda não tenha, basta instalar via `pip`:
```bash
pip install uv
```
### 1. Clonar o repositório
```bash
git clone https://github.com/andretorre102/chamados-ads.git
cd chamados-ads
```

### 2. Instalar as dependências
Para sincronizar as dependências exatas registradas no arquivo de bloqueio (`uv.lock`), execute:
```bash
uv sync --locked
```

### 3. Executar a aplicação

#### Ambiente Local:
```bash
uv run flask run
```

#### No GitHub Codespaces:
```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

---

#### Endereços da Documentação

[Interface interativa (Swagger UI)](http://localhost:5000/apidocs/)
[Especificação OpenAPI (JSON)](http://localhost:5000/apispec_1.json)

## Endpoints Disponíveis

| Método | Endpoint | Descrição | Retorno de Sucesso |
| :---: | :---: | :--- | :--- |
| `GET` | `/` | Retorna o status de funcionamento da API de chamados | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200 OK` |
| `GET` | `/chamados/<id>` | Consulta um chamado específico por seu ID | `200 OK` |
| `PUT` | `/chamados/<id>` | Atualiza um chamado específico por seu ID | `200 OK` |
| `DELETE` | `/chamados/<id>` | Exclui um chamado específico por seu ID | `204 no content OK` |

---

### Exemplos de Requisições e Testes (Etapa 2) - Com uso da extensão Postman no VS Code

#### 1. Verificação de Status da API
Via navegador ou terminal:
```bash
curl -i http://localhost:5000/
```
**Resposta esperada (`200 OK`):**
```json
{
  "mensagem": "API de chamados em funcionamento"
}

```
**Postman:**

![Verificação inicial no Postman](screenshots/1_verificacao_inicial.jpg)

#### 2. Cadastrar Novo Chamado

![Inclusão de chamados](screenshots/2_inclusao_chamado.jpg)

#### 3. Listar Todos os Chamados

![Listagem dos Chamados](screenshots/3_listagem.jpg)

#### 4. Consultar Chamado por ID

![Consulta Chamados por ID](screenshots/4_consulta_chamados_por_id.jpg)

**Caso o ID não exista (`404 Not Found`):**
```json
{
  "mensagem": "Chamado não encontrado"
}
```
### Exemplos de Requisições e Testes (Etapa 3) - Na interface interativa Swagger UI

Clique aqui: [TESTES.md](TESTES.md)

---


