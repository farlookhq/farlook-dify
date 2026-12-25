import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx
from dify_plugin.entities.tool import ToolRuntime
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

sys.path.insert(0, str(Path(__file__).parent / "plugin"))
from provider.farlook import FarlookProvider
from tools.extract import Extract
from tools.search import Search


class PluginTest(unittest.TestCase):
    def setUp(self):
        self.runtime = ToolRuntime(
            credentials={"api_key": "test"}, session_id=None, user_id=None
        )
        http = patch("client.httpx.request")
        self.send = http.start()
        self.addCleanup(http.stop)
        self.result = self.send.return_value.json

    def test_auth(self):
        self.result.return_value = {"authenticated": True, "scopes": ["search"]}
        FarlookProvider().validate_credentials(self.runtime.credentials)
        self.assertEqual(
            self.send.call_args.args, ("GET", "https://farlook.dev/v1/auth/status")
        )
        self.assertEqual(
            self.send.call_args.kwargs["headers"]["Authorization"], "Bearer test"
        )
        self.result.return_value["scopes"] = ["usage"]
        FarlookProvider().validate_credentials(self.runtime.credentials)
        self.result.return_value["authenticated"] = False
        with self.assertRaises(ToolProviderCredentialValidationError):
            FarlookProvider().validate_credentials(self.runtime.credentials)

    def test_search(self):
        self.result.return_value = {"results": [], "request_id": "1"}
        messages = list(
            Search(self.runtime, None).invoke({"query": "docs", "max_results": 2})
        )
        self.assertEqual(messages[0].message.json_object["results"], [])
        self.assertEqual(messages[1].message.text, "No matching sources.")
        self.assertEqual(
            self.send.call_args.kwargs["json"], {"query": "docs", "max_results": 2}
        )

    def test_extract(self):
        url = "https://example.org/"
        self.result.return_value = {
            "request_id": "2",
            "data": [{"content": {"markdown": "# Page"}, "url": url}],
        }
        messages = list(Extract(self.runtime, None).invoke({"url": url}))
        self.assertEqual(messages[0].message.json_object["url"], url)
        self.assertEqual(messages[1].message.text, "# Page")

    def test_invalid(self):
        for cls, args in [
            (Search, {"query": "x", "max_results": 11}),
            (Extract, {"url": "https://a:b@example.org"}),
        ]:
            with self.assertRaises(ValueError):
                list(cls(self.runtime, None).invoke(args))
        self.send.assert_not_called()

    def test_redaction(self):
        self.send.side_effect = httpx.TimeoutException("private")
        with self.assertRaisesRegex(RuntimeError, "Could not read") as ctx:
            list(Search(self.runtime, None).invoke({"query": "docs"}))
        self.assertNotIn("private", str(ctx.exception))
