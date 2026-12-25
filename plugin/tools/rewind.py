from dify_plugin import Tool
from operations import execute


class Rewind(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("rewind", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
