from contextlib import contextmanager
from unittest.mock import MagicMock, AsyncMock, Mock

import pytest
from fastapi import Request


@pytest.fixture
def mock_database():
    class MockDatabaseLocal:
        def __init__(self):
            self.connection = MagicMock()
            self.cursor = MagicMock()
            self.connection.cursor.return_value = self.cursor

        @contextmanager
        def connect(self):
            yield self.connection
            
    return MockDatabaseLocal()

@pytest.fixture
def mock_client_repository():
    mock_repo = Mock()
    mock_repo.list_clientss = AsyncMock()
    mock_repo.get_client = AsyncMock()
    mock_repo.create_client = AsyncMock()
    mock_repo.update_client = AsyncMock()
    mock_repo.delete_client = AsyncMock()
    return mock_repo


@pytest.fixture
def mock_user_repository():
    mock_repo = Mock()
    mock_repo.get_user_by_email_password = AsyncMock()
    mock_repo.get_user_by_email = AsyncMock()
    mock_repo.create_user = AsyncMock()
    return mock_repo

@pytest.fixture
def mock_request():
    return Mock(spec=Request)