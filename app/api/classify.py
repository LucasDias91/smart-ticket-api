from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_classification_service
from app.schemas.classification import ClassifyRequest, ClassifyResponse
from app.services.classification_service import ClassificationService
from app.services.errors import InvalidTicketTextError

router = APIRouter(prefix="/classify", tags=["classify"])


@router.post(
    "",
    summary="Classificar chamado",
    description=(
        "Recebe o texto do chamado e devolve a categoria sugerida. "
        "Enquanto o modelo treinado não estiver no back-end, a API usa um classificador provisório."
    ),
    response_model=ClassifyResponse,
)
def classify_ticket(
    payload: ClassifyRequest,
    service: ClassificationService = Depends(get_classification_service),
) -> ClassifyResponse:
    try:
        return service.classify(payload.texto)
    except InvalidTicketTextError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=exc.detail,
        ) from exc
