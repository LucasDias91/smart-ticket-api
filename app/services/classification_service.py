from app.core.config import MAX_TEXT_LENGTH, MIN_TEXT_LENGTH
from app.ml.categories import CATEGORIES, CATEGORY_HINTS
from app.schemas.classification import CategoryResponse, ClassifyResponse, HealthResponse
from app.services.errors import InvalidTicketTextError
from app.services.model_service import ModelService

_AVISO = (
    "A categoria é uma sugestão automática de triagem e deve ser revisada pelo atendente."
)


class ClassificationService:
    def __init__(self, model_service: ModelService) -> None:
        self._model = model_service

    def classify(self, texto: str) -> ClassifyResponse:
        cleaned = self._normalize(texto)
        categoria, confianca = self._model.predict(cleaned)
        return ClassifyResponse(
            categoria=categoria,
            confianca=confianca,
            fonte=self._model.source,
            aviso=_AVISO,
        )

    def list_categories(self) -> list[CategoryResponse]:
        return [
            CategoryResponse(nome=nome, descricao=CATEGORY_HINTS[nome])
            for nome in CATEGORIES
        ]

    def health(self) -> HealthResponse:
        return HealthResponse(
            status="ok",
            modelo_carregado=self._model.model_loaded,
            fonte=self._model.source,
        )

    def _normalize(self, texto: str) -> str:
        cleaned = " ".join(texto.split())
        if len(cleaned) < MIN_TEXT_LENGTH:
            raise InvalidTicketTextError(
                f"O texto do chamado precisa ter pelo menos {MIN_TEXT_LENGTH} caracteres."
            )
        if len(cleaned) > MAX_TEXT_LENGTH:
            raise InvalidTicketTextError(
                f"O texto do chamado pode ter no máximo {MAX_TEXT_LENGTH} caracteres."
            )
        return cleaned
