from dify_plugin import Tool
from operations import execute


class AuthStatus(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("auth_status", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
