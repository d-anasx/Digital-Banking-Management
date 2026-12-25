
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app.accounts.service_impl import AccountServiceImpl
from app.users.models import UserStatus
from app.accounts.exceptions import InvalidAccountException


@pytest.fixture
def account_service():
    db = MagicMock()
    user_service = MagicMock()
    role_service = MagicMock()
    
    service = AccountServiceImpl(
        db = db,
        user_service = user_service,
        role_service= role_service
    )
    
    service.repository = MagicMock()
    
    return service

def test_validate_client_success(account_service):
    client = SimpleNamespace(
        id_role = 1,
        status = UserStatus.ACTIF
    )
    
    role = SimpleNamespace(nom="CLIENT")
    
    account_service.user_service.get_user_by_id.return_value = client
    account_service.role_service.get_role_by_id.return_value = role
    
    result = account_service.validate_client(1)
    
    assert result == client
    
def test_validate_client_rejects_blocked_client(account_service):
    client = SimpleNamespace(
            id_role = 1,
            status = UserStatus.BLOQUE
        )
    role = SimpleNamespace(nom="CLIENT")
    
    account_service.user_service.get_user_by_id.return_value = client
    account_service.role_service.get_role_by_id.return_value = role
    
    with pytest.raises(InvalidAccountException):
        account_service.validate_client(1)