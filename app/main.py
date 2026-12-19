from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.categories import router as categories_router
from app.api.classify import router as classify_router
from app.api.health import router as health_router

OPENAPI_TAGS = [
    {
        "name": "classify",
        "description": "Recebe o texto do chamado e devolve a categoria sugerida.",
    },
    {
        "name": "categories",
        "description": "Lista as filas de triagem disponíveis.",
    },
    {
        "name": "health",
        "description": "Informa se o modelo treinado já está embarcado no back-end.",
    },
]


app = FastAPI(
    title="Smart Ticket API",
    description=(
        "Classifica chamados a partir do texto. "
        "O modelo de machine learning será carregado de forma embarcada no back-end."
    ),
    version="0.1.0",
    openapi_tags=OPENAPI_TAGS,
    docs_url="/swagger",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix="/api")
app.include_router(categories_router, prefix="/api")
app.include_router(classify_router, prefix="/api")
