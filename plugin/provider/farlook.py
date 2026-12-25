from client import request
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class FarlookProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            status = request(credentials, "auth/status")
            if not status.get("authenticated") or not {
                "search",
                "extract",
            }.intersection(status.get("scopes", [])):
                raise ValueError("Enable search or extract on the Farlook key.")
        except (ValueError, RuntimeError) as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
