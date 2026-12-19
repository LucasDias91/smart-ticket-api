from fastapi import APIRouter, Depends

from app.api.deps import get_classification_service
from app.schemas.classification import CategoryResponse
from app.services.classification_service import ClassificationService

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get(
    "",
    summary="Listar categorias",
    description="Devolve as filas usadas na triagem dos chamados.",
    response_model=list[CategoryResponse],
)
def list_categories(
    service: ClassificationService = Depends(get_classification_service),
) -> list[CategoryResponse]:
    return service.list_categories()
