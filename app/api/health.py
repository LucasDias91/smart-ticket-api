from fastapi import APIRouter, Depends

from app.api.deps import get_classification_service
from app.schemas.classification import HealthResponse
from app.services.classification_service import ClassificationService

router = APIRouter(prefix="/health", tags=["health"])


@router.get(
    "",
    summary="Status da API",
    description="Informa se o modelo treinado já está carregado no back-end.",
    response_model=HealthResponse,
)
def health(
    service: ClassificationService = Depends(get_classification_service),
) -> HealthResponse:
    return service.health()
