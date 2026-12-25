from client import request
from dify_plugin import Tool


class Search(Tool):
    def _invoke(self, tool_parameters: dict):
        query = tool_parameters["query"].strip()
        count = float(tool_parameters.get("max_results", 3))
        if not query or not count.is_integer() or not 1 <= count <= 10:
            raise ValueError("Provide a query and an integer limit of 1 to 10.")
        page = request(
            self.runtime.credentials,
            "search",
            {"query": query, "max_results": int(count)},
        )
        rows = page["results"]
        yield self.create_json_message(
            {"results": rows, "request_id": page["request_id"]}
        )
        text = "\n\n".join(f"{r['title']}\n{r['url']}\n{r['content']}" for r in rows)
        yield self.create_text_message(text or "No matching sources.")
