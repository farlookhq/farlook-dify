from dify_plugin import Tool
from operations import execute


class CreateMonitor(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("create_monitor", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
