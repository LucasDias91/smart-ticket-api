# Smart Ticket — Backend

API REST em **FastAPI**. Recebe o texto de um chamado e devolve a categoria sugerida pelo pipeline SVM embarcado em `app/ml/artifacts/chamados_pipeline.joblib`. O holdout usado na avaliação fica em `data/test_holdout.csv`.

O notebook de treino está em `notebook/mvp_classificador_chamados.ipynb` e abre no Colab por este link: [Abrir no Colab](https://colab.research.google.com/github/LucasDias91/smart-ticket-api/blob/main/notebook/mvp_classificador_chamados.ipynb).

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
| GET | `/api/health` | Status da API e confirmação de que o modelo SVM está carregado |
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

## Testes

Na pasta `smart-ticket-api`, com o ambiente virtual ativo:

```bash
pytest -v
```

Além dos testes da API, `tests/test_model_performance.py` recarrega o pipeline embarcado, avalia o holdout em `data/test_holdout.csv` e falha se acurácia, F1 weighted ou F1 macro ficarem abaixo dos limites. Trocar o `.joblib` por um modelo pior interrompe essa checagem.

## Software seguro

A base pública já substitui trechos sensíveis por `xxxx`. A API segue a mesma disciplina no MVP.

- **Minimização.** A predição usa só o texto enviado. Identificador e data de abertura não entram no modelo.
- **Entrada.** `POST /api/classify` exige entre 10 e 8000 caracteres depois da limpeza de espaços. Payload curto ou longo demais volta `422`.
- **Persistência.** A API não grava o texto do chamado em banco, arquivo ou cache.
- **Log.** O processo não registra o corpo da requisição. Em produção, o log deve guardar categoria e status HTTP, sem o texto completo.
- **Modelo.** O back-end carrega apenas `app/ml/artifacts/chamados_pipeline.joblib`, artefato deste treino. Não há carga de pickle enviado pelo cliente.
- **Anonimização.** Em uso real, nome, CPF, telefone, e-mail e número de conta devem ser removidos ou mascarados antes de qualquer armazenamento ou reentrenamento.
- **CORS.** `allow_origins=["*"]` vale só para desenvolvimento. Em produção, a origem deve ficar restrita ao front publicado.
- **Decisão humana.** A resposta inclui aviso de que a categoria é sugestão de triagem e precisa de revisão do atendente.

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
