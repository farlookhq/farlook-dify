from dify_plugin import Tool
from operations import execute


class MonitorHistory(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("monitor_history", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
