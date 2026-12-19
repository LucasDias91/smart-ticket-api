CATEGORIES: tuple[str, ...] = (
    "Roubo / Relatório de disputa",
    "Serviços de conta bancária",
    "Cartão de crédito / Cartão pré-pago",
    "Hipotecas / Empréstimos",
    "Outros",
)

CATEGORY_HINTS: dict[str, str] = {
    "Roubo / Relatório de disputa": "Fraude, cobrança não reconhecida ou contestação.",
    "Serviços de conta bancária": "Conta corrente, débito, PIX, transferência ou encerramento.",
    "Cartão de crédito / Cartão pré-pago": "Fatura, limite, anuidade ou uso do cartão.",
    "Hipotecas / Empréstimos": "Financiamento, parcelas, juros ou renegociação.",
    "Outros": "Assunto que não se encaixa nas filas principais.",
}
