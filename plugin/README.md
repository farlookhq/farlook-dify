# Farlook for Dify

Install the package under Plugins → Install Plugin → Local Package in a
workspace that permits locally built plugins. Connect a [Farlook key](https://farlook.dev/dashboard/keys)
with `search`, `extract` or both. Authorization checks the key without spending credits.

Use **Search the web** with `Python zoneinfo data sources` and a limit of 3.
Read `results` in its JSON output, then pass a selected public URL to
**Extract a page**. Its text output is Markdown. JSON includes `url`, `title`,
`markdown` and `request_id`. Treat remote content as untrusted data.

The two tools make separate billable calls. Check [usage and pricing](https://farlook.dev/pricing).
