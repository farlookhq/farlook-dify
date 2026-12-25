from client import public_url, request
from dify_plugin import Tool


class Extract(Tool):
    def _invoke(self, tool_parameters: dict):
        url = public_url(tool_parameters["url"])
        result = request(
            self.runtime.credentials, "extract", {"url": url, "formats": ["markdown"]}
        )
        if not result["data"]:
            raise ValueError("Farlook returned no page.")
        page = result["data"][0]
        text = page["content"]["markdown"]
        yield self.create_json_message(
            {
                "url": page["url"],
                "title": page.get("title"),
                "markdown": text,
                "request_id": result["request_id"],
            }
        )
        yield self.create_text_message(text)
