# =====================================================
# ATIVIDADE FULLSTACK - FASTAPI + REACT
# =====================================================

# Estrutura do projeto
# ├── backend/
# │   ├── main.py
# │   ├── date.json
# │   ├── requirements.txt
# │   └── Dockerfile
# └── frontend/
#     ├── src/App.js
#     ├── package.json
#     └── Dockerfile

# =====================================================
# PASSO 1 - BACKEND
# =====================================================

# Entrar na pasta backend
cd backend

# Criar requirements.txt
echo "fastapi
uvicorn
pydantic" > requirements.txt

# Criar main.py
echo "from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

class Person(BaseModel):
    id: int
    name: str
    age: int

DB: List[Person] = [
    Person(id=1,name=\"Jamila\", age=22),
    Person(id=2,name=\"Alex\", age=18),
    Person(id=3,name=\"Ali\", age=15)
]

@app.get(\"/api01\")
def api01():
    return DB

@app.get(\"/api02\")
def api02():
    with open(\"./date.json\", \"r\") as file:
        date = json.load(file)
    return date" > main.py

# Criar date.json
echo '[
  { "id": 1, "name": "Pedro", "age": 22 },
  { "id": 2, "name": "Camila", "age": 21 },
  { "id": 3, "name": "Seu Zé", "age": 50 }
]' > date.json

# Criar Dockerfile do backend
echo "FROM python:3.12-slim
WORKDIR /api
COPY ./requirements.txt /api/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /api/requirements.txt
COPY . /api
CMD [\"uvicorn\", \"main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]" > Dockerfile

# =====================================================
# PASSO 2 - FRONTEND
# =====================================================

# Entrar na pasta frontend
cd ../frontend

# Criar package.json
echo '{
  "name": "frontend",
  "version": "0.1.0",
  "private": true,
  "dependencies": {
    "axios": "^1.13.2",
    "react": "^19.2.3",
    "react-dom": "^19.2.3",
    "react-scripts": "5.0.1"
  },
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build",
    "test": "react-scripts test",
    "eject": "react-scripts eject"
  }
}' > package.json

# Criar src/App.js
mkdir -p src
echo "import './App.css';
import axios from 'axios';
import { useState, useEffect } from 'react';

function App() {
  const [data, setData] = useState([]);

  useEffect(() => {
    const path = window.location.pathname;

    axios.get(\`http://backend:8000\${path}\`)
      .then(res => setData(res.data))
      .catch(err => console.error('Erro ao carregar dados:', err));
  }, []);

  return (
    <div>
      {data.map(p => <p key={p.id}>{p.id} {p.name} {p.age}</p>)}
    </div>
  );
}

export default App;" > src/App.js

# Criar Dockerfile do frontend
echo "FROM node:17-alpine
WORKDIR /app
COPY package*.json /app/
RUN npm install --silent
RUN npm install -g react-scripts@5.0.0
RUN apk add --no-cache curl
COPY . ./
CMD [\"npm\", \"start\"]" > Dockerfile

# =====================================================
# PASSO 3 - BUILD DO DOCKER
# =====================================================

# Build backend
cd ../backend
docker build -t backend .

# Build frontend
cd ../frontend
docker build -t frontend .

# =====================================================
# PASSO 4 - CRIAR REDE DOCKER
# =====================================================

docker network create foobar

# =====================================================
# PASSO 5 - RODAR CONTAINERS
# =====================================================

# Rodar backend
docker run -d --name backend --network foobar -p 8000:8000 backend

# Rodar frontend
docker run -d --name frontend --network foobar -p 3000:3000 frontend

# =====================================================
# PASSO 6 - TESTAR
# =====================================================

# No navegador, acessar:
# API01: http://localhost:3000/api01
# API02: http://localhost:3000/api02

# No backend direto (opcional):
# API01: http://localhost:8000/api01
# API02: http://localhost:8000/api02

# =====================================================
# PASSO 7 - PARAR CONTAINERS
# =====================================================

docker stop frontend backend
docker network rm foobar
