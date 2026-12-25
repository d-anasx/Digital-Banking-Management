
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app.assignments.service_impl import AffectationServiceImpl
from app.assignments.exceptions import InvalidAssignmentException
from app.users.models import UserStatus

@pytest.fixture
def assignment_service():
    db = MagicMock()
    user_service = MagicMock()
    role_service = MagicMock()
    
    service = AffectationServiceImpl(
        db = db, user_service=user_service , role_service=role_service
    )
    
    service.repository = MagicMock()
    
    return service

def test_validate_users_success(assignment_service):
    client = SimpleNamespace(
        id_role = 1,
        status = UserStatus.ACTIF
    )
    
    manager = SimpleNamespace(
        id_role = 2,
        status = UserStatus.ACTIF
    )
    
    assignment_service.user_service.get_user_by_id.side_effect = [client, manager]
    
    assignment_service.role_service.get_role_by_id.side_effect = [
        SimpleNamespace(nom="CLIENT"),
        SimpleNamespace(nom="GESTIONNAIRE")
    ]
    
    result = assignment_service.validate_users(1, 2)

    assert result is None
    

def test_validate_users_raises_error_for_wrong_client_role(
    assignment_service
):
    client = SimpleNamespace(
        id_role=1,
        status=UserStatus.ACTIF
    )

    manager = SimpleNamespace(
        id_role=2,
        status=UserStatus.ACTIF
    )

    assignment_service.user_service.get_user_by_id.side_effect = [
        client,
        manager
    ]

    assignment_service.role_service.get_role_by_id.side_effect = [
        SimpleNamespace(nom="GESTIONNAIRE"),
        SimpleNamespace(nom="GESTIONNAIRE")
    ]

    with pytest.raises(InvalidAssignmentException):
        assignment_service.validate_users(1, 2)
