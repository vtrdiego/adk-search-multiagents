# Multi-Agent Orchestrator com Google ADK

Esta aplicação foi desenvolvida utilizando o **Google Agent Development Kit (ADK)**. Ela demonstra a implementação de uma arquitetura de sistema multiagente baseada no padrão *"Agent as a Tool"* (Agente como Ferramenta).

O sistema opera através de um **Agente Orquestrador** central que, dependendo da natureza da pergunta do usuário, decide delegar a tarefa para um agente especialista em documentação corporativa (Vertex AI Search), para um agente de busca na web (Google Search), ou realizar uma busca híbrida combinando as duas fontes.

> **Importante:** Esta é uma aplicação de teste para demonstrar capacidades de orquestração multiagente e uso de tools nativas do Google Cloud.

## Arquitetura da Solução

O fluxo da aplicação funciona da seguinte maneira:

1.  **Agente Orquestrador (`root_agent`)**:
    * Utiliza o modelo **Gemini 2.5 Pro**.
    * Contém instruções via **Prompt**.
    * Analisa a intenção do usuário.
    * Não possui conhecimento externo direto, mas tem acesso a dois "sub-agentes" encapsulados como ferramentas (`AgentTool`).

2.  **Agente Vertex Search (`agent_vertex`)**:
    * Equipado com a tool nativa `VertexAiSearchTool`.
    * **Função**: Consulta um Data Store privado no Google Cloud contendo dados do repositório "AI Applications".

3.  **Agente Google Search (`agent_google`)**:
    * Equipado com a tool nativa `Google Search`.
    * **Função**: Realiza buscas na web aberta para responder a perguntas gerais ou eventos recentes.

## Pré-requisitos

Antes de executar, certifique-se de ter:
* Um projeto no Google Cloud Platform (GCP) com a API do Vertex AI habilitada.
* Um **Data Store** criado no Vertex AI Search contendo seus documentos.
* Credenciais de autenticação configuradas localmente (`gcloud auth application-default login`).

## Configuração

1.  **Crie e ative um ambiente virtual:**
    ```bash
    python -m venv venv
    
    # Linux/Mac
    source venv/bin/activate
    
    # Windows
    venv\Scripts\activate
    ```

2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure as variáveis de ambiente:**
    Crie um arquivo `.env` na raiz do projeto e preencha com suas configurações:
    
    ```ini
    MODEL=gemini-2.5-pro
    PROJECT_ID=seu-project-id
    LOCATION=us-central1
    VERTEX_DATASTORE=seu-datastore-id
    ```

## Como Executar

Esta aplicação foi desenvolvida para ser testada através da interface web do ADK.

Inicie a aplicação:
```bash
adk web