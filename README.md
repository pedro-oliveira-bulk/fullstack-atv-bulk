# Atividade Fullstack: Docker + FastAPI + React

Este repositório contém uma atividade prática de uma aplicação Fullstack utilizando **Docker**. Consiste em um backend em **FastAPI** e um frontend em **React**, comunicando-se através de uma rede interna do Docker.

## Tecnologias Utilizadas

* **Backend:** Python 3.12, FastAPI, Uvicorn.
* **Frontend:** React 19, Axios.
* **DevOps:** Docker (Dockerfile e Docker Networks).

## Estrutura e Instalação

### 1. Configuração do Backend

O backend fornece duas rotas principais: `/api01` (dados em memória) e `/api02` (dados de um arquivo JSON).

```bash
# Entrar na pasta
cd backend

# Criar os arquivos necessários
touch requirements.txt main.py date.json Dockerfile

```

**Principais endpoints:**

* `GET /api01`: Retorna uma lista estática de usuários (Jamila, Alex, Ali).
* `GET /api02`: Retorna dados lidos do arquivo `date.json`.

### 2. Configuração do Frontend

O frontend é uma aplicação React que consome os dados do backend dinamicamente com base na URL acessada.

```bash
# Entrar na pasta
cd ../frontend

# Criar estrutura básica
mkdir -p src
touch package.json src/App.js Dockerfile

```

> O frontend utiliza o nome do serviço `backend:8000` para se comunicar internamente via rede Docker.

## Build com Docker

Siga os passos abaixo para construir as imagens e rodar os containers.

### Passo 1: Build das Imagens

```bash
# Build do Backend
cd backend
docker build -t backend .

# Build do Frontend
cd ../frontend
docker build -t frontend .

```

### Passo 2: Configuração da Rede e Execução

Criamos uma rede isolada para que os containers consigam se comunicar pelo nome.

```bash
# Criar a rede
docker network create foobar

# Rodar o Backend
docker run -d --name backend --network foobar -p 8000:8000 backend

# Rodar o Frontend
docker run -d --name frontend --network foobar -p 3000:3000 frontend

```

## Testes

Após rodar os containers, você pode acessar a aplicação no seu navegador:

| Interface | URL | Descrição |
| --- | --- | --- |
| **Frontend (API 01)** | `http://localhost:3000/api01` | Visualização dos dados da API 01 no React |
| **Frontend (API 02)** | `http://localhost:3000/api02` | Visualização dos dados da API 02 no React |
| **Backend Direto** | `http://localhost:8000/api01` | Resposta JSON direta do FastAPI |


## Parar

Para parar os serviços e remover a rede criada, utilize os comandos:

```bash
# Parar e remover containers
docker stop frontend backend

# Remover a rede
docker network rm foobar

```
