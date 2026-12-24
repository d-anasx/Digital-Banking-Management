from app.transactions.models import Transaction
from app.transactions.schemas import TransactionResponse


def transaction_to_response(
    transaction: Transaction
) -> TransactionResponse:
    return TransactionResponse.model_validate(transaction)