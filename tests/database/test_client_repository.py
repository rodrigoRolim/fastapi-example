import pytest
from app.database.client_repository import ClientRepository

@pytest.fixture
def client_repository(mock_database):
    return ClientRepository(mock_database)

class TestClientRepository:
    @pytest.mark.asyncio
    async def test_list_clientss_return_empty_list(self, client_repository, mock_database):
        mock_database.cursor.fetchall.return_value = []

        result = await client_repository.list_clients()

        assert result == []
        mock_database.cursor.execute.assert_called_once_with(
            "SELECT id, name, email, phone FROM clients"
        )

    @pytest.mark.asyncio
    async def test_list_clients_return_list_with_clients(self, client_repository, mock_database):
        mock_database.cursor.fetchall.return_value = [
            (1, "João Silva", "joao@example.com", "11999999999"),
            (2, "Maria Santos", "maria@example.com", "11888888888")
        ]

        result = await client_repository.list_clients()

        assert len(result) == 2
        assert result[0].id_ == 1
        assert result[0].name == "João Silva"
        assert result[0].email == "joao@example.com"
        assert result[0].phone == "11999999999"
        assert result[1].id_ == 2
        assert result[1].name == "Maria Santos"
        assert result[1].email == "maria@example.com"
        assert result[1].phone == "11888888888"
    
    @pytest.mark.asyncio
    async def test_get_existing_client(self, client_repository, mock_database):
        mock_database.cursor.fetchone.return_value = (1, "João Silva", "joao@example.com", "11999999999")

        result = await client_repository.get_client(1)

        assert result is not None
        assert result.id_ == 1
        assert result.name == "João Silva"
        assert result.email == "joao@example.com"
        assert result.phone == "11999999999"
        mock_database.cursor.execute.assert_called_once_with(
            "SELECT id, name, email, phone FROM clients WHERE id = ?", (1,)
        )

    @pytest.mark.asyncio
    async def test_get_not_found_client(self, client_repository, mock_database):
        mock_database.cursor.fetchone.return_value = None

        result = await client_repository.get_client(1)

        assert result is None
    
