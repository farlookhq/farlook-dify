from dify_plugin import Tool
from operations import execute


class WebhookStatus(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("webhook_status", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
