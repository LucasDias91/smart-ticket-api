from app.services.classification_service import ClassificationService
from app.services.model_service import ModelService

_model_service = ModelService()
_classification_service = ClassificationService(_model_service)


def get_classification_service() -> ClassificationService:
    return _classification_service
