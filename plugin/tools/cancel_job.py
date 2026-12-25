from dify_plugin import Tool
from operations import execute


class CancelJob(Tool):
    def _invoke(self, tool_parameters: dict):
        result = execute("cancel_job", tool_parameters, self.runtime.credentials)
        yield self.create_json_message(result)
