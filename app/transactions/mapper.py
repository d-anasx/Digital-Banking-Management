from app.transactions.models import Transaction
from app.transactions.schemas import TransactionResponse


def transaction_to_response(
    transaction: Transaction
) -> TransactionResponse:

    return TransactionResponse(
        id=transaction.id,
        type=transaction.type,
        montant=transaction.montant,
        date=transaction.date,
        motif=transaction.motif,
        idcompte_source=transaction.idcompte_source,
        idcompte_destination=transaction.idcompte_destination
    )