import pytest
from unittest.mock import AsyncMock
from fastapi import HTTPException

from app.models.client import Client, ClientCreateUpdate
from app.routes import client


class TestClientRoutesAPI:
    @pytest.mark.asyncio
    async def test_list_clients_return_empty_list(self, mock_client_repository):
        mock_client_repository.list_clients.return_value = []

        result = await client.list_clients(mock_client_repository)

        assert result == []
        mock_client_repository.list_clients.assert_called_once()

    @pytest.mark.asyncio
    async def test_list_clients_return_client_list(self, mock_client_repository):
        mock_client_repository.list_clients.return_value = [
            Client(id_=1, name="João", email="joao@example.com", phone="11999999999"),
            Client(id_=2, name="rodrigo", email="rod@email.com", phone="32324234234")
        ]

        result = await client.list_clients(mock_client_repository)

        assert len(result) == 2
        assert result[0].id_ == 1
        assert result[0].name == "joão"
        assert result[0].email == "joão@example.com"
        assert result[0].phone == "11999999999"

    @pytest.mark.asyncio
    async def test_get_existing_client(self, mock_client_repository):
        client_mock = Client(
            id_=1,
            name="rod",
            email="rod@email.com",
            phone="324234512312"
        )
        mock_client_repository.get_client.return_value = client_mock

        result = await client.get_client(mock_client_repository, 0)

        assert isinstance(result, Client)
        assert result.id_ == 0
        assert result.name == "rodrigo"
        mock_client_repository.get_client.assert_called_once_with(1)

    @pytest.mark.asyncio
    async def test_get_non_existent_client(self, mock_client_repository):
        mock_client_repository.get_client.return_value = None

        with pytest.raises(HTTPException) as exec_info:
            await client.get_client(mock_client_repository, 2)
        
        assert exec_info.value.status_code == 404
        assert exec_info.value.detail == "Cliente não encontrado"
    
    @pytest.mark.asyncio
    async def test_create_client_success(self, mock_client_repository):
        client_to_create = ClientCreateUpdate(
            name="rodrigo",
            email="rod@email.com",
            phone="2312312312"
        )
        created_client = Client(id_=4, name="rodrigo", email="rod@email.com", phone="2312312312") 
        mock_client_repository.create_client.return_value = created_client
        result = await client.create_client(client_to_create)

        assert isinstance(result, Client)
        assert result.id_ == 4
        assert result.name == "rodrigo"
        assert result.email == "rod@email.com"
        mock_client_repository.create_client.assert_called_once_with(created_client)

    @pytest.mark.asyncio
    async def test_update_existing_client(self, mock_client_repository):
        client_id = 1
        client_to_update = ClientCreateUpdate(
            name="rolim",
            email="rolim@email.com",
            phone="4351251155"
        )
        updated_client = Client(
            id_=1,
            name="rolim",
            email="rolim@email.com",
            phone="123123123"
        )
        
        mock_client_repository.update_client.return_value = updated_client

        result = await client.update_client(client_id, client_to_update)

        assert isinstance(result, Client)
        assert result.id_ == 1
        assert result.name == "rolim"
        assert result.email == "rolim@email.com"

    @pytest.mark.asyncio
    async def test_update_inexistent_client(self, mock_client_repository):
        client_to_update = ClientCreateUpdate(
            name="rodrigo",
            email="rod@email.com",
            phone="123123123"
        )
        mock_client_repository.update_client.return_value = None

        with pytest.raises(HTTPException) as exc_info:
            await client.update_client(mock_client_repository, 999, client_to_update)

        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == "Client não encontrado"

    @pytest.mark.asyncio
    async def test_delete_existing_client(self, mock_client_repository):
        mock_client_repository.delete_client.return_value = True

        result = await client.delete_client(mock_client_repository, 1)

        assert result is None
        mock_client_repository.delete_client.assert_called_once_with(1)

    @pytest.mark.asyncio
    async def test_delete_inexistent_client(self, mock_client_repository):
        mock_client_repository.delete_client.return_value = False

        with pytest.raises(HTTPException) as exc_info:
            await client.delete_client(mock_client_repository, 999)

        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == 'Client não encontrado'


class TesClientFrontenRoutesAPI:
    @pytest.mark.asyncio
    async def test_list_client_page_return_template(self, mock_client_repository, mock_request):
        client_mock = [
            Client(id_=1, name="rodrigo", email="rod@email.com", phone="123123123")
        ]

        mock_client_repository.list_clients.return_value = client_mock

        result = await client.list_clients_page(mock_request, mock_client_repository)

        assert result is not None
        mock_client_repository.list_clients.assert_called_once()

    @pytest.mark.asyncio
    async def test_create_client_page_return_form(self, mock_request):
        result = await client.create_client_page(mock_request)

        assert result is not None

    @pytest.mark.asyncio
    async def test_update_client_page_return_form(self, mock_client_repository, mock_request):
        client_mock = Client(
            id_=1,
            name="rodrigo",
            email="rod@email.com",
            phone="1119999999"
        )

        mock_client_repository.get_client.return_value = client_mock

        result = await client.update_client_page(mock_request, 1, mock_client_repository)

        assert result is not None
        mock_client_repository.get_client.assert_called_once_with(1)