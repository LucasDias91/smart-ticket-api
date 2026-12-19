from app.ml.categories import CATEGORIES

_KEYWORDS: dict[str, tuple[str, ...]] = {
    "Roubo / Relatório de disputa": (
        "roubo",
        "fraude",
        "disputa",
        "contest",
        "não reconheço",
        "nao reconheco",
        "não reconheco",
        "cobrança indevida",
        "cobranca indevida",
        "clonaram",
        "furto",
    ),
    "Serviços de conta bancária": (
        "conta banc",
        "conta corrente",
        "débito",
        "debito",
        "pix",
        "transferência",
        "transferencia",
        "encerrar a conta",
        "saldo",
        "extrato",
        "ted",
        "doc",
    ),
    "Cartão de crédito / Cartão pré-pago": (
        "cartão",
        "cartao",
        "fatura",
        "limite",
        "anuidade",
        "crédito",
        "credito",
        "pré-pago",
        "pre-pago",
        "contactless",
    ),
    "Hipotecas / Empréstimos": (
        "hipoteca",
        "empréstimo",
        "emprestimo",
        "financiamento",
        "parcela",
        "juros",
        "renegocia",
        "consignado",
        "imóvel",
        "imovel",
    ),
}


def classify_with_keywords(texto: str) -> tuple[str, float]:
    normalized = texto.casefold()
    scores = {category: 0 for category in CATEGORIES}

    for category, keywords in _KEYWORDS.items():
        scores[category] = sum(1 for keyword in keywords if keyword in normalized)

    best_category = max(scores, key=scores.get)
    best_score = scores[best_category]
    if best_score == 0:
        return "Outros", 0.42

    confidence = min(0.55 + (0.1 * best_score), 0.92)
    return best_category, round(confidence, 2)
