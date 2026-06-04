import pytest
from app.database.user_repository import UserRepository, UserCreateUpdate

@pytest.fixture
def user_repository(mock_database):
    return UserRepository(mock_database)

class TestUserRepository:
    @pytest.mark.asyncio
    async def test_get_user_by_email_password_success(self, user_repository, mock_database):
        mock_database.cursor.fetchone.return_value = (1, "rodrigo rolim", "rod@email.com", "1234")

        result = await user_repository.get_user_by_email_password("rod@email.com", "1234")

        assert result is not None
        assert result.id_ == 1
        assert result.name == "rodrigo rolim"
        assert result.email == "rod@email.com"
    
        mock_database.cursor.execute.assert_called_once_with(
            "SELECT id, name, email from users WHERE email = ?, password = ?",
            ("rod@email.com", "1234")
        )

    @pytest.mark.asyncio
    async def test_get_user_invalid_credentials_by_email_password(self, user_repository, mock_database):
        mock_database.cursor.fetchone.return_value = None

        result = await user_repository.get_user_by_email_password("rod@email.com", "1234")

        assert result is None
    
    @pytest.mark.asyncio
    async def test_get_existing_user_by_email(self, user_repository, mock_database):
        mock_database.cursor.fetchone.return_value = (1, "rodrigo rolim" , "rod@email.com")

        result = await user_repository.get_user_by_email("rod@email.com")

        assert result is not None
        assert result.id_ == 1
        assert result.name == "rodrigo rolim"
        assert result.email == "rod@email.com"
        mock_database.cursor.execute.assert_called_once_with(
            "SELECT id, name, email FROM users WHERE email = ?",
            ("rod@email.com",)
        )
    
    @pytest.mark.asyncio
    async def test_get_non_existen_user_by_email(self, user_repository, mock_database):
        mock_database.cursor.fetchone.return_value = None

        result = await user_repository.get_user_by_email("rod@email.com")

        assert result is not None

    @pytest.mark.asyncio
    async def test_create_user_success(self, user_repository, mock_database):
        mock_database.cursor.lastrowid = 1

        user_create = UserCreateUpdate(
            name="rodrigo rolim",
            email="rod@email.com",
            password="1234"
        )

        result = await user_repository.create_user(user_create)

        assert result.id_ == 1
        assert result.name == "rodrigo rolim"
        assert result.email == "rod@email.com"
        mock_database.cursor.execute.assert_called_once_with(
            "INSER INTO users (name, email, password) VALUES (?, ?, ?)",
            ("rodrigo rolim", "rod@email.com")
        )