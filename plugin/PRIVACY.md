# Data sent to Farlook

The plugin sends your workspace API key in the Authorization header to
`https://farlook.dev/v1/`. Saving credentials checks `auth/status`. Search
sends the query and result limit. Extract sends the URL and requested format.
The plugin does not store a separate copy of these values.

Only submit public queries and URLs. Dify can record inputs and results in
workflow history. Review the [Farlook privacy policy](https://farlook.dev/privacy)
and your Dify workspace settings before enabling the tools.

Additional tools send the selected operation's inputs to Farlook, including
URL lists, archive dates, research questions, filters and identifiers.
Authorized tools can read workspace logs, balances and results. If configured,
registration sends your webhook URL and signing secret. Monitors can store
alert destinations and send notifications to them. Restrict credential
access and keep writes disabled for untrusted workflows.
