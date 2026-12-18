from app.accounts.models import Account
from app.accounts.schemas import AccountResponse


def account_to_response(account: Account) -> AccountResponse:
    return AccountResponse(
        id=account.id,
        numerocompte=account.numerocompte,
        solde=account.solde,
        typecompte=account.typecompte,
        statut=account.statut,
        dateouverture=account.dateouverture,
        iduser=account.iduser
    )