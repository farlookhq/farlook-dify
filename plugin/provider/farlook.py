from client import request
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class FarlookProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            status = request(credentials, "auth/status")
            if not status.get("authenticated"):
                raise ValueError("A valid Farlook key is required.")
        except (ValueError, RuntimeError) as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
