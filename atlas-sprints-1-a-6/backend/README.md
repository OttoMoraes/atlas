# Atlas API

## Execução local

1. Copie `.env.example` para `.env` na raiz.
2. Execute `docker compose up --build`.
3. A API fica em `http://localhost:8000/api/v1/` e o contrato navegável em `http://localhost:8000/api/docs/`.

## Testes

Com Python 3.12 e PostgreSQL disponíveis: `pip install -r requirements.txt` e `pytest`. Em CI, execute migrations antes dos testes de integração.

