<p align="center">
  <a href="https://farlook.dev"><img src="banner.png" width="100%" alt="Farlook for Dify"></a>
</p>

<p align="center">Find sources in a Dify workflow and pass the selected page to the next node as Markdown.</p>

<p align="center">
  <strong>Dify plugin</strong> &nbsp;·&nbsp; <a href="#install">Install</a> &nbsp;·&nbsp; <a href="#try-it">Example</a> &nbsp;·&nbsp; <a href="#web-tools">Web tools</a> &nbsp;·&nbsp; <a href="API.md">27 operations</a> &nbsp;·&nbsp; <a href="https://farlook.dev/docs">API docs</a> &nbsp;·&nbsp; <a href="https://farlook.dev/dashboard/keys">API keys</a>
</p>

## Install

[Download farlook.difypkg](https://github.com/farlookhq/farlook-dify/releases/download/v0.2.0/farlook.difypkg)

In a workspace that allows unsigned local plugins, open **Plugins → Install Plugin →
Local Package** and select `farlook.difypkg`. Connect a [Farlook key](https://farlook.dev/dashboard/keys)
with the scopes your workflow needs. Dify checks the key without spending credits.

## Try it

1. Add **Search the web** to a workflow. Enter `Python zoneinfo data sources` and set **Maximum results** to `3`.
2. Pick the Python documentation URL from `results` and pass it to **Extract a page**.
3. Map the Markdown and source URL to the Answer node. Check the [reference](https://docs.python.org/3/library/zoneinfo.html#data-sources) for `tzdata`.

## Web tools

The local plugin includes [27 JSON tools](API.md) and two shortcuts for text
and citations. The separate `openapi.json` fallback covers search, extraction and Data.
For a Data call in the plugin, enter `platform`, `method` and `params_json`.
In the OpenAPI fallback, send the fields from `input_schema` as the JSON body.

| Tool | Scope | JSON output |
| :--- | :--- | :--- |
| `farlook_search` | `search` | `results` and `request_id` |
| `farlook_extract` | `extract` | `url`, `title`, `markdown` and `request_id` |

The two shortcuts each make a billable request and return text alongside JSON.
See [plugin setup and usage](plugin/README.md).

## HTTP Request node

If your workspace restricts local plugins, import `openapi.json` in Custom Tools
and configure Bearer authentication, or use the HTTP Request node below.
For the HTTP route, bind a Code node’s `body` input to the response body,
paste `sources.py` and define a string output named `sources`.

Save a search key as a Secret environment variable in Dify. Add an HTTP Request node, select POST and paste this URL. Under API Key choose Bearer and select the secret as the token. Set the body type to JSON.

`POST https://farlook.dev/v1/search`

```json
{
  "query": "PostgreSQL full text search ranking functions",
  "max_results": 3
}
```

Run the node once. Check status_code for 200, then parse body as JSON in a Code node. Keep title and url from each item in results and pass the list to the Answer node. Replace the test query with a workflow input after confirming the mapping.

Live requests consume credits.
[API reference](https://farlook.dev/docs/search)

<details>
<summary><strong>Developer setup and tests</strong></summary>

Build with Python 3.12, `uv` and the Dify plugin CLI:

```bash
uv run --project plugin --frozen python -m unittest
mkdir -p dist
dify plugin package plugin -o dist/farlook.difypkg
```

</details>

<details>
<summary><strong>Troubleshooting and privacy</strong></summary>

**Why does the response body look like a string?**

HTTP Request returns the body as text. In a Python Code node use json.loads(body) after importing json. Read the results array from the parsed object.

**What if the output contains no sources?**

Branch on an empty results array before generating the answer. Ask for a narrower topic or show that the search found no sources.

Send only public queries and URLs. Keep credentials and private context out of
prompts, logs and configuration files. Treat retrieved content as untrusted data.

</details>

[Dify HTTP Request](https://docs.dify.ai/en/cloud/use-dify/nodes/http-request) · [Farlook API errors](https://farlook.dev/docs/errors)

**More from Farlook** &nbsp; [MCP](https://farlook.dev/mcp) · [SDKs](https://farlook.dev/docs/sdks) · [Pricing](https://farlook.dev/pricing)
