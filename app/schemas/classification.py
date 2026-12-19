from pydantic import BaseModel, Field

from app.core.config import MAX_TEXT_LENGTH, MIN_TEXT_LENGTH


class ClassifyRequest(BaseModel):
    texto: str = Field(
        ...,
        min_length=MIN_TEXT_LENGTH,
        max_length=MAX_TEXT_LENGTH,
        description="Texto do chamado a classificar.",
    )


class ClassifyResponse(BaseModel):
    categoria: str
    confianca: float | None = Field(
        None,
        ge=0,
        le=1,
        description="Confiança da predição, quando o classificador informar.",
    )
    fonte: str = Field(..., description="model quando o pipeline treinado está embarcado; stub só se o arquivo ainda não existir.")
    aviso: str


class CategoryResponse(BaseModel):
    nome: str
    descricao: str


class HealthResponse(BaseModel):
    status: str
    modelo_carregado: bool
    fonte: str
