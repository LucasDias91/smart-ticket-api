# Smart Ticket — Backend

API REST em **FastAPI**. Recebe o texto de um chamado e devolve a categoria sugerida. O modelo de machine learning entra depois, embarcado em `app/ml/artifacts/chamados_pipeline.joblib`. Enquanto o arquivo não existir, a API usa um classificador provisório por palavras-chave, com o mesmo contrato HTTP.

Camadas (igual ao Weather Movies): rotas (`app/api/`) → serviços (`app/services/`) → schemas (`app/schemas/`). Configuração em `app/core/`.

## Início rápido com `start.bat` (Windows)

Na pasta `smart-ticket-api`, execute **`start.bat`**. O script cria `.venv`, instala `requirements.txt` e abre o Swagger.

## Execução manual

Use Python 3.10+ a partir desta pasta.

```bash
python -m venv .venv
```

Ative o ambiente:

- **Windows:** `.venv\Scripts\activate`
- **Linux / macOS:** `source .venv/bin/activate`

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Documentação:

- Swagger: http://127.0.0.1:8000/swagger
- ReDoc: http://127.0.0.1:8000/redoc

## Docker

```bash
docker build -t smart-ticket-api .
docker run --rm -p 8000:8000 smart-ticket-api
```

## Endpoints

| Método | Rota | Uso |
|--------|------|-----|
| GET | `/api/health` | Status da API e se o modelo já está carregado |
| GET | `/api/categories` | Filas de triagem |
| POST | `/api/classify` | Classifica o texto do chamado |

Exemplo:

```json
{ "texto": "Não reconheço essa compra no meu cartão de crédito." }
```

## Categorias

- Roubo / Relatório de disputa
- Serviços de conta bancária
- Cartão de crédito / Cartão pré-pago
- Hipotecas / Empréstimos
- Outros

CORS está configurado para desenvolvimento (`allow_origins=["*"]`).

## Estrutura

```
app/
  api/            # rotas HTTP (Swagger)
  core/           # configuração / .env
  ml/             # categorias e artefato do modelo
  schemas/        # Pydantic (entrada/saída)
  services/       # regras de negócio e carga do classificador
  main.py         # FastAPI
```
