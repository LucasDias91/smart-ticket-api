import csv

import joblib
from sklearn.metrics import accuracy_score, f1_score

from app.core.config import BASE_DIR, MODEL_PATH
from app.ml.categories import CATEGORIES

HOLD_OUT_PATH = BASE_DIR / "data" / "test_holdout.csv"
MIN_ACCURACY = 0.87
MIN_F1_WEIGHTED = 0.87
MIN_F1_MACRO = 0.86


def _load_holdout() -> tuple[list[str], list[str]]:
    texts: list[str] = []
    labels: list[str] = []
    with HOLD_OUT_PATH.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            texts.append(row["descricao_reclamacao"])
            labels.append(row["categoria"])
    return texts, labels


def test_model_artifact_loads() -> None:
    assert MODEL_PATH.exists()
    pipeline = joblib.load(MODEL_PATH)
    assert hasattr(pipeline, "predict")


def test_holdout_has_labeled_tickets() -> None:
    assert HOLD_OUT_PATH.exists()
    texts, labels = _load_holdout()
    assert len(texts) == len(labels)
    assert len(texts) > 0
    assert set(labels) <= set(CATEGORIES)


def test_pipeline_predicts_a_holdout_ticket() -> None:
    pipeline = joblib.load(MODEL_PATH)
    texts, _labels = _load_holdout()
    prediction = pipeline.predict([texts[0]])[0]
    assert prediction in CATEGORIES


def test_holdout_metrics_stay_above_thresholds() -> None:
    pipeline = joblib.load(MODEL_PATH)
    texts, labels = _load_holdout()
    predicted = pipeline.predict(texts)

    accuracy = accuracy_score(labels, predicted)
    f1_weighted = f1_score(labels, predicted, average="weighted")
    f1_macro = f1_score(labels, predicted, average="macro")

    assert accuracy >= MIN_ACCURACY, (
        f"Acurácia {accuracy:.4f} abaixo do limite {MIN_ACCURACY:.2f}."
    )
    assert f1_weighted >= MIN_F1_WEIGHTED, (
        f"F1 weighted {f1_weighted:.4f} abaixo do limite {MIN_F1_WEIGHTED:.2f}."
    )
    assert f1_macro >= MIN_F1_MACRO, (
        f"F1 macro {f1_macro:.4f} abaixo do limite {MIN_F1_MACRO:.2f}."
    )
