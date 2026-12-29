from dify_plugin import Tool
from operations import execute


class DataPlatforms(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("data_platforms", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
