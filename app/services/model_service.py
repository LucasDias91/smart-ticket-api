from pathlib import Path

from app.core.config import MODEL_PATH
from app.services.errors import ModelLoadError
from app.services.stub_classifier import classify_with_keywords


class ModelService:
    def __init__(self, model_path: Path = MODEL_PATH) -> None:
        self._model_path = model_path
        self._pipeline = None
        self._source = "stub"
        self._load_if_available()

    @property
    def source(self) -> str:
        return self._source

    @property
    def model_loaded(self) -> bool:
        return self._pipeline is not None

    def predict(self, texto: str) -> tuple[str, float | None]:
        if self._pipeline is None:
            return classify_with_keywords(texto)

        prediction = self._pipeline.predict([texto])[0]
        confidence = self._confidence(texto)
        return str(prediction), confidence

    def _load_if_available(self) -> None:
        if not self._model_path.exists():
            return

        try:
            import joblib
        except ImportError as exc:
            raise ModelLoadError("joblib não está instalado para carregar o modelo.") from exc

        try:
            self._pipeline = joblib.load(self._model_path)
            self._source = "model"
        except Exception as exc:  # noqa: BLE001 - falha de artefato precisa virar erro de carga
            raise ModelLoadError(f"Não foi possível carregar o modelo em {self._model_path}.") from exc

    def _confidence(self, texto: str) -> float | None:
        if self._pipeline is None or not hasattr(self._pipeline, "predict_proba"):
            return None
        probabilities = self._pipeline.predict_proba([texto])[0]
        return round(float(max(probabilities)), 4)
