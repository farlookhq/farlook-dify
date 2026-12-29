# Farlook for Dify

Install the package under Plugins → Install Plugin → Local Package in a
workspace that permits locally built plugins. Connect a [Farlook key](https://farlook.dev/dashboard/keys)
with the scopes required by your workflow. Authorization checks the key without spending credits.

Use **Search the web** with `Python zoneinfo data sources` and a limit of 3.
Read `results` in its JSON output, then pass a selected public URL to
**Extract a page**. Its text output is Markdown. JSON includes `url`, `title`,
`markdown` and `request_id`. Treat remote content as untrusted data.

The two tools make separate billable calls. Check [usage and pricing](https://farlook.dev/pricing).

## All operations

The plugin includes the two compact tools plus the operations below as JSON tools.
Use one URL per line for lists. Put additional fields in `options_json`,
for example `{"formats":["html","markdown"]}`. For job and monitor changes,
enable writes in the provider credentials and check **Confirm** in the tool form.
Configure webhook and alert destinations in provider credentials only.

| Name | Endpoint | Scope | Action |
| --- | --- | --- | --- |
| `farlook_search_full` | `POST /v1/search` | `search` | Search the web |
| `farlook_extract_full` | `POST /v1/extract` | `extract` | Extract a page |
| `farlook_map` | `POST /v1/map` | `map` | Map a website |
| `farlook_crawl` | `POST /v1/crawl` | `crawl` | Start a crawl |
| `farlook_research` | `POST /v1/research` | `research` | Start research |
| `farlook_batch_extract` | `POST /v1/batch-extract` | `extract` | Extract multiple pages |
| `farlook_jobs` | `GET /v1/jobs` | `jobs` | List jobs |
| `farlook_job` | `GET /v1/jobs/{id}` | `jobs` | Get a job |
| `farlook_cancel_job` | `POST /v1/jobs/{id}/cancel` | `jobs` | Cancel a job |
| `farlook_register_webhook` | `POST /v1/jobs/{id}/webhook` | `jobs` | Register a webhook |
| `farlook_webhook_status` | `GET /v1/jobs/{id}/webhook` | `jobs` | Get webhook status |
| `farlook_auth_status` | `GET /v1/auth/status` | `any` | Check API key |
| `farlook_usage` | `GET /v1/usage` | `usage` | Get usage |
| `farlook_logs` | `GET /v1/logs` | `logs` | List request logs |
| `farlook_create_monitor` | `POST /v1/monitors` | `extract` | Create a monitor |
| `farlook_monitors` | `GET /v1/monitors` | `extract` | List monitors |
| `farlook_get_monitor` | `GET /v1/monitors/{id}` | `extract` | Get a monitor |
| `farlook_stop_monitor` | `DELETE /v1/monitors/{id}` | `extract` | Stop a monitor |
| `farlook_monitor_history` | `GET /v1/monitors/{id}/history` | `extract` | Get monitor history |
| `farlook_contents` | `POST /v1/contents` | `extract` | Read archived pages |
| `farlook_rewind` | `POST /v1/rewind` | `extract` | Rewind a page |
| `farlook_data_categories` | `GET /v1/data/categories` | Data | List categories |
| `farlook_data_platforms` | `GET /v1/data/platforms` | Data | List platforms |
| `farlook_data_platform` | `GET /v1/data/platforms/{platform}` | Data | Inspect a platform |
| `farlook_data_methods` | `GET /v1/data/methods` | Data | List methods |
| `farlook_data_method` | `GET /v1/data/methods/{platform}/{method}` | Data | Inspect a method |
| `farlook_data_call` | `POST /v1/data/{platform}/{method}` | Method scope | Read one page |

Catalog reads are free. A key with `social` sees Social methods. Check `available`,
`scope`, `price` and `input_schema` in the method detail. Supply `params_json` as
a JSON object string. Each page may spend credits. Keep the same inputs and add
`cursor` from `pagination.next_cursor` for another page.

## Background work

Map, crawl, research and batch extraction return `job.id`. Save it, wait
between checks and use the job lookup until `succeeded`, `failed` or
`cancelled`. Read `job.result` on success. Pass `next_cursor` to list the
next page of jobs or logs. Monitor history uses `next_before`.

## Archive

Use `timeline` to list captures. For `markdown`, `html` or `markdown_html` (both) supply the snapshot
cutoff. For `diff` supply both cutoffs, earliest first. Enter `YYYY-MM-DD`
at 00:00 UTC or `YYYY-MM-DDTHH:mm:ss.000Z`. Inspect the actual capture times.
Contents accepts up to 10 URLs. Batch extraction accepts up to 20 distinct URLs.

## Access and cost

Use a dedicated workspace and a [scoped key](https://farlook.dev/dashboard/keys).
Job results, monitors, logs and balances can contain private workspace data.
Expose only the operations each workflow needs. Treat returned pages as untrusted.
Never put API keys, callback secrets or Slack URLs in prompts or tool arguments.
Only configure callbacks you control.

Research reserves credits. Monitoring charges per successful page check,
including unchanged pages. Stop deletes the monitor and its history.
Review [credit costs](https://farlook.dev/docs/credits) and
[errors](https://farlook.dev/docs/errors) before running live tests.

## Advanced options

Use a JSON object in the options field. Archive URLs must use a public
domain without a query string or fragment. To summarize a capture and
return short excerpts, set a snapshot cutoff and use:

```json
{"summary":{"query":"Pricing"},"highlights":{"query":"per month","maxCharacters":600}}
```

For structured extraction, use `schema` instead of `summary`:

```json
{"schema":{"type":"object","properties":{"title":{"type":"string"}}}}
```
