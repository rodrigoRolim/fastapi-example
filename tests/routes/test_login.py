import pytest
from fastapi.responses import RedirectResponse

from app.models.user import User
from app.routes import login

class TestRoutesLogin:
    @pytest.mark.asyncio
    async def test_login_page_return_template(self, mock_request):
        result = await login.login_page(mock_request)

        assert result is not None

    @pytest.mark.asyncio
    async def test_login_with_valid_credentials_redirect(self, mock_user_repository, mock_request):
        user_mock = User(
            id_=1,
            name="rodrigo",
            email="rod@email.com"
        )
        mock_user_repository.get_user_by_email_password.return_value = user_mock

        result = await login.login(
            mock_user_repository,
            mock_request,
            email="rodrigo@email.com",
            password="1234"
        )

        assert isinstance(result, RedirectResponse)
        assert result.status_code == 303
        assert result.headers["location"] == '/'
        assert "session_token" in result.header.get("set-cookie", "")

        mock_user_repository.get_user_by_email_password.assert_called_once_with(
            "rodrigo@email.com",
            "1234"
        )