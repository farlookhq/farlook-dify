from dify_plugin import Tool
from operations import execute


class SearchFull(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("search", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
