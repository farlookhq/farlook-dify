# Data sent to Farlook

The plugin sends your workspace API key in the Authorization header to
`https://farlook.dev/v1/`. Saving credentials checks `auth/status`. Search
sends the query and result limit. Extract sends the URL and requested format.
The plugin does not store a separate copy of these values.

Only submit public queries and URLs. Dify can record inputs and results in
workflow history. Review the [Farlook privacy policy](https://farlook.dev/privacy)
and your Dify workspace settings before enabling the tools.
