from dify_plugin import Tool
from operations import execute


class RegisterWebhook(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("register_webhook", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
