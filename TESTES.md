# Testes das Rotas da API de Chamados

O presente arquivo registra os testes executados para todas as 6 rotas criadas em `app.py` (`GET /`, `POST /chamados`, `GET /chamados`, `GET /chamados/{chamado_id}`, `PUT /chamados/{chamado_id}` e `DELETE /chamados/{chamado_id}`), seguindo o roteiro de validação do CRUD em memória via Swagger UI (`/apidocs/`).

## Verificação Inicial — Status da API (`GET /`)
- **Operação executada:** `GET /`
- **Resultado esperado:** HTTP 200 e objeto JSON informando que a API está em funcionamento.
- **Status e resultado observados:** HTTP 200
  ```json
  {
    "mensagem": "API de chamados em funcionamento"
  }
  ```
- **Situação:** ✅ Sucesso

![Verificação inicial](screenshots/0_verificacao_inicial.jpg)

## Teste 1 — Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 e array JSON vazio (`[]`).
- **Status e resultado observados:** HTTP 200
  ```json
  []
  ```
- **Situação:** ✅ Sucesso

![Listagem Vazia](screenshots/1_listagem_vazia.jpg)

## Teste 2 — Cadastrar dois chamados diferentes
- **Operação executada:** `POST /chamados`
- **JSON enviado (Chamado 1):**
  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }
  ```
- **JSON enviado (Chamado 2):**
  ```json
  {
    "titulo": "Projetor sem sinal HDMI",
    "descricao": "O projetor da sala 04 não reconhece o notebook.",
    "solicitante": "Carlos",
    "prioridade": "alta"
  }
  ```
- **Resultado esperado:** HTTP 201 em ambos os cadastros, com IDs distintos e `status` inicial igual a `"aberto"`.
- **Status e resultado observados (Chamado 1):** HTTP 201
  ```json
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  }
  ```
- **Status e resultado observados (Chamado 2):** HTTP 201
  ```json
  {
    "id": 2,
    "titulo": "Projetor sem sinal HDMI",
    "descricao": "O projetor da sala 04 não reconhece o notebook.",
    "solicitante": "Carlos",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```
- **Situação:** ✅ Sucesso

![Inclusão de dois chamados distintos](screenshots/2_inclusao_de_dois_chamados.jpg)

## Teste 3 — Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 contendo os dois registros cadastrados no Passo 2.
- **Status e resultado observados:** HTTP 200
  ```json
  [
    {
      "id": 1,
      "titulo": "Impressora sem conexão",
      "descricao": "A impressora do laboratório não aparece na rede.",
      "solicitante": "Ana",
      "prioridade": "media",
      "status": "aberto"
    },
    {
      "id": 2,
      "titulo": "Projetor sem sinal HDMI",
      "descricao": "O projetor da sala 04 não reconhece o notebook.",
      "solicitante": "Carlos",
      "prioridade": "alta",
      "status": "aberto"
    }
  ]
  ```
- **Situação:** ✅ Sucesso

![Consulta dos Chamados Criados no Teste anterior](screenshots/3_listagem_chamados_criados.jpg)

## Teste 4 — Consultar cada chamado pelo ID
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP 200 e os dados correspondentes a cada identificador.
- **Status e resultado observados (`GET /chamados/1`):** HTTP 200
  ```json
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  }
  ```
- **Status e resultado observados (`GET /chamados/2`):** HTTP 200
  ```json
  {
    "id": 2,
    "titulo": "Projetor sem sinal HDMI",
    "descricao": "O projetor da sala 04 não reconhece o notebook.",
    "solicitante": "Carlos",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```
- **Situação:** ✅ Sucesso

![Consulta o Chamado de id 1](screenshots/4.1_consulta_chamado_id1.jpg)
![Consulta o Chamado de id 2](screenshots/4.1_consulta_chamado_id2.jpg)

## Teste 5 — Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
  ```json
  {
    "titulo": "Impressora sem conexão no laboratório 2",
    "descricao": "Cabo de rede reconectado, aguardando teste de impressão.",
    "solicitante": "Ana",
    "prioridade": "alta",
    "status": "em_andamento"
  }
  ```
- **Resultado esperado:** HTTP 200, preservando o mesmo ID (`1`) com os campos atualizados.
- **Status e resultado observados:** HTTP 200
  ```json
  {
    "mensagem": "Chamado editado com sucesso",
    "chamado": {
      "id": 1,
      "titulo": "Impressora sem conexão no laboratório 2",
      "descricao": "Cabo de rede reconectado, aguardando teste de impressão.",
      "solicitante": "Ana",
      "prioridade": "alta",
      "status": "em_andamento"
    }
  }
  ```
- **Situação:** ✅ Sucesso

![Atualiza chamado](screenshots/5_atualiza_chamado.jpg)

## Teste 6 — Consultar os dois chamados novamente
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP 200 em ambos, com o primeiro chamado atualizado e o segundo preservado sem alterações.
- **Status e resultado observados (`GET /chamados/1`):** HTTP 200
  ```json
  {
    "id": 1,
    "titulo": "Impressora sem conexão no laboratório 2",
    "descricao": "Cabo de rede reconectado, aguardando teste de impressão.",
    "solicitante": "Ana",
    "prioridade": "alta",
    "status": "em_andamento"
  }
  ```
- **Status e resultado observados (`GET /chamados/2`):** HTTP 200
  ```json
  {
    "id": 2,
    "titulo": "Projetor sem sinal HDMI",
    "descricao": "O projetor da sala 04 não reconhece o notebook.",
    "solicitante": "Carlos",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```
- **Situação:** ✅ Sucesso

![Consulta após atualização](screenshots/6_consulta_apos_atualizacao.jpg)

## Teste 7 — Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP 204, sem corpo de resposta.
- **Status e resultado observados:** HTTP 204 — *(corpo vazio)*
- **Situação:** ✅ Sucesso

![Exclusão do Chamado de Id 1](screenshots/7_exclusao_chamado_id1.jpg)

## Teste 8 — Consultar o chamado excluído
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP 404 e mensagem JSON informando que o chamado não foi encontrado.
- **Status e resultado observados:** HTTP 404
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
- **Situação:** ✅ Sucesso

![Consulta chamado após exclusão](screenshots/8_consulta_chamado_apos_exclusao.jpg)

## Teste 9 — Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 contendo apenas o segundo chamado.
- **Status e resultado observados:** HTTP 200
  ```json
  [
    {
      "id": 2,
      "titulo": "Projetor sem sinal HDMI",
      "descricao": "O projetor da sala 04 não reconhece o notebook.",
      "solicitante": "Carlos",
      "prioridade": "alta",
      "status": "aberto"
    }
  ]
  ```
- **Situação:** ✅ Sucesso

![Lista todos os chamados (após a exclusão anterior)](screenshots/9_consulta_todos_chamados_apos_exclusao.jpg)

## Teste 10 — Atualizar e excluir um ID inexistente
- **Operação executada:** `PUT /chamados/999` e `DELETE /chamados/999`
- **JSON enviado (`PUT /chamados/999`):**
  ```json
  {
    "titulo": "Impressora sem conexão no laboratório 2",
    "descricao": "Cabo de rede reconectado, aguardando teste de impressão.",
    "solicitante": "Ana",
    "prioridade": "alta",
    "status": "em_andamento"
  }
  ```
- **Resultado esperado:** HTTP 404 em ambas as operações, sem alterar os registros existentes.
- **Status e resultado observados (`PUT /chamados/999`):** HTTP 404
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
![Tenta atualizar chamado inexistente](screenshots/10.1_atualiza_chamado_inexistente.jpg)

- **Status e resultado observados (`DELETE /chamados/999`):** HTTP 404
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
![Tenta excluir chamado inexistente](screenshots/10.2_exclui_chamado_inexistente.jpg)

- **Conferência de integridade (`GET /chamados`):** HTTP 200 — o chamado de ID `2` permaneceu intacto.
- **Situação:** ✅ Sucesso
