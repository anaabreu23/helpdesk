# 🛠️ TRABALHO PRÁTICO: API HELPDESK (MVC)

Este é um projeto educacional desenvolvido como exercício prático avaliativo para a turma de **Desenvolvimento Python**. A aplicação consiste em uma API REST para gerenciamento de chamados de suporte técnico, estruturada sob a **Arquitetura em Camadas (MVC)** utilizando **Flask** e **Flask-SQLAlchemy** com banco de dados **SQLite**.

---

## 🏗️ Arquitetura do Projeto

O projeto segue rigorosamente o princípio de separação de responsabilidades (SoC), garantindo que cada camada gerencie apenas sua respectiva função:

```text
helpdesk/
├── controllers/       # Recebe requisições HTTP, valida o payload e retorna respostas JSON
│   ├── chamado_controller.py
│   └── usuario_controller.py
├── services/          # Centraliza as regras de negócio e validações lógicas
│   ├── chamado_service.py
│   └── usuario_service.py
├── repositories/      # Executa as operações e consultas de banco de dados via SQLAlchemy
│   ├── chamado_repository.py
│   └── usuario_repository.py
├── models/            # Define os esquemas e mapeamentos físicos das tabelas do banco de dados
│   ├── chamado.py
│   └── usuario.py
├── routers/           # Mapeia as rotas HTTP e endpoints da aplicação
│   └── routers.py
├── database.py        # Configura a instância do SQLAlchemy
├── app.py             # Ponto de entrada (inicializa a aplicação e registra o Blueprint)
└── teste_helpdesk.bat # Script automatizado de testes de integração via cURL
```

---

## 📋 Entidades e Relacionamentos

### 👥 Usuário
Atributos para gerenciamento dos solicitantes e técnicos do sistema:
*   `id` (Chave Primária, numérico)
*   `nome` (Obrigatorio, texto)
*   `email` (Obrigatório, único no sistema, texto)
*   `setor` (Obrigatório, texto)

### 🎫 Chamado
Atributos para registro de chamados de suporte:
*   `id` (Chave Primária, numérico)
*   `titulo` (Obrigatório, mínimo de 5 caracteres)
*   `descricao` (Obrigatório, mínimo de 10 caracteres)
*   `prioridade` (Apenas valores: `Baixa`, `Média`, `Alta`)
*   `status` (Valores: `Aberto`, `Em atendimento`, `Encerrado` - Padrão inicial: `Aberto`)
*   `tecnico_id` (Opcional, chave estrangeira de Usuário)
*   `usuario_id` (Obrigatório, chave estrangeira de Usuário existente)
*   `data_abertura` (Preenchida automaticamente)
*   `data_fechamento` (Preenchida no encerramento)

> **Relacionamento**: Um Usuário pode ter vários chamados (`1:N`). Cada chamado pertence a apenas um Usuário.

---

## 🛑 Regras de Negócio Implementadas

### Usuários
1.  **Unicidade**: Não é permitido cadastrar dois usuários com o mesmo e-mail.
2.  **Integridade Referencial**: Não é permitida a exclusão de um usuário que possua chamados cadastrados na base de dados.

### Chamados
1.  **Validação de Tamanho**: O título deve conter pelo menos 5 caracteres e a descrição pelo menos 10 caracteres.
2.  **Consistência**: O chamado deve ser obrigatoriamente vinculado a um usuário cadastrado.
3.  **Limite de Chamados Ativos**: Um usuário não pode possuir mais de **5 chamados ativos** (status diferente de "Encerrado") com prioridade **Alta** ao mesmo tempo.
4.  **Transições de Status**:
    *   Apenas as transições sequenciais são permitidas: `Aberto` ➔ `Em atendimento` ➔ `Encerrado`.
    *   Não é permitido alterar o status de chamados já `Encerrados`.
    *   Não é permitida a transição direta de `Aberto` para `Encerrado`.

---

## 🔌 Endpoints da API

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| **GET** | `/usuarios` | Lista todos os usuários cadastrados |
| **POST** | `/usuarios` | Cadastra um novo usuário |
| **GET** | `/usuarios/<id>` | Detalha as informações de um usuário |
| **PUT** | `/usuarios/<id>` | Atualiza dados de um usuário existente |
| **DELETE** | `/usuarios/<id>` | Remove um usuário (se não houver chamados vinculados) |
| **GET** | `/usuarios/<id>/chamados` | Lista todos os chamados abertos por um usuário |
| **GET** | `/chamados` | Lista todos os chamados do sistema |
| **POST** | `/chamados` | Registra um novo chamado (status inicial "Aberto") |
| **GET** | `/chamados/<id>` | Detalha as informações de um chamado específico |
| **PUT** | `/chamados/<id>` | Atualiza informações de um chamado |
| **DELETE** | `/chamados/<id>` | Exclui um chamado do sistema |
| **PATCH** | `/chamados/<id>/iniciar` | Transiciona o status do chamado para "Em atendimento" |
| **PATCH** | `/chamados/<id>/encerrar` | Transiciona o status do chamado para "Encerrado" |
| **GET** | `/chamados/abertos` | Filtra e lista apenas chamados no status "Aberto" |
| **GET** | `/chamados/prioridade/<prioridade>` | Filtra chamados por prioridade (`Baixa`, `Média`, `Alta`) |
| **GET** | `/estatisticas` | Retorna o painel consolidador de métricas do sistema |

---

## 🧪 Validação e Testes Automatizados

A pasta raiz do projeto conta com o utilitário **`teste_helpdesk.bat`**, um script em lote projetado para automatizar os testes de integração contra a API local.

### Como o arquivo `.bat` funciona:
O script executa **15 etapas ordenadas de testes**, utilizando requisições `cURL` consecutivas para testar as camadas de rotas e persistência sob estresse e conformidade:
1.  **Criação de Massa de Dados**: Cria usuários normais de teste (Técnico e Solicitante) e valida a resposta de sucesso `201 Created`.
2.  **Validação de Regras de Bloqueio (Cenários de Erro)**:
    *   Tenta duplicar um e-mail de usuário (Espera: `400 Bad Request` com mensagem de erro).
    *   Tenta cadastrar dados com campos obrigatórios ausentes.
    *   Tenta criar chamados vinculados a usuários inexistentes.
    *   Tenta criar chamados com títulos inferiores a 5 caracteres.
    *   Tenta enviar prioridades fora da lista permitida (ex: "Urgente").
3.  **Transições de Fluxo de Chamados**:
    *   Inicia o atendimento de um chamado (Espera: `200 OK` e status alterado para "Em atendimento").
    *   Tenta violar o fluxo lógico, encerrando um chamado diretamente do status "Aberto" sem passar por atendimento (Espera: `400 Bad Request`).
    *   Encerra o chamado em atendimento (Espera: `200 OK` e `data_fechamento` preenchida).
4.  **Estatísticas e Métricas**: Consulta o endpoint `/estatisticas` para comprovar que as contagens batem precisamente com a massa de dados processada.
5.  **Bloqueio de Exclusão**: Tenta excluir o usuário com chamados ativos/cadastrados (Espera: `400 Bad Request`).

> **Como rodar os testes**:
> 1. Inicie a API Flask rodando `python app.py`.
> 2. Em outra janela do terminal (Prompt de Comando do Windows), execute `./teste_helpdesk.bat`.

---

## 🎯 Padronização do Tratamento de Erros: `ValueError` na Camada Service

Como boa prática arquitetural de design de software, adotou-se o uso do levantamento de exceções nativas **`ValueError`** dentro da camada de **Serviços (Service)** para gerenciar violações de regras de negócio.
Desta maneira, podemos personalizar o uso do try/except criando o nosso próprio padrão de respostas aos erros encontrados.

### Por que esse padrão foi adotado?
1.  **Separação Clara de Conceitos**: A camada de *Service* não conhece conceitos da web (como objetos `Response`, `jsonify` ou códigos de status HTTP). Ela deve apenas validar lógica pura. Ao disparar uma exceção como `raise ValueError("Mensagem descritiva")`, ela sinaliza um erro de valor inválido independentemente de ser uma API web ou uma interface console.
2.  **Captura Segura e Centralizada no Controller**: Os controladores executam as ações de serviço dentro de blocos de tratamento `try/except`:
    ```python
    try:
        usuario = UsuarioService.criar_usuario(dados)
        return jsonify(usuario.to_dict()), 201
    except ValueError as e:
        return jsonify({"message": str(e)}), 400
    ```
    Isso impede que exceções quebrem a execução do servidor Flask (gerando erros silenciosos ou crashes do sistema), capturando de maneira confiável a mensagem descritiva da regra violada e devolvendo-a em formato JSON amigável com o código de resposta HTTP correto (como o `400 Bad Request` ou `404 Not Found`).