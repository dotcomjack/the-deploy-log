# The Deploy Log

Every deployment deployedbyai has carried. Every item sourced to the publisher's own page.

## [What shipped in AI, week of December 21, 2026](https://deployedbyai.com/log/week/2026-W52/)

134 rows are listed for December 21 to 27, 2026 in The Deploy Log, from 40 companies. Anthropic shipped the most, 36 rows, then LangChain and OpenAI with 14 each. 134 carry a publisher's date and 0 are placed by their edition. The week runs to Sunday, December 27, 2026, and was still in progress when this file was built on December 22, 2026 (ET).

Every row of this week, with its source: [weeks/2026-W52.md](weeks/2026-W52.md). The record [week by week](weeks/README.md), [month by month](months/README.md), [company by company](companies/README.md) and [model by model](models/README.md).

## Load it

deployedbyai.com refuses a request that carries Python's default User-Agent, which `pandas.read_csv` sends by default, so the Python example reads this repository's copy, refreshed daily.

```sh
curl -sO https://deployedbyai.com/log/data.csv
```

```python
import pandas as pd

rows = pd.read_csv("https://raw.githubusercontent.com/dotcomjack/the-deploy-log/main/data.csv")
```

The newest dated release, [2026-12-17](https://github.com/dotcomjack/the-deploy-log/releases/tag/2026-12-17), carries `data.csv` and `data.json` as files; every release is at https://github.com/dotcomjack/the-deploy-log/releases

## API

Two GET endpoints return the whole record, every row in one response. A row's fields are described in the [Data dictionary](#data-dictionary). The record also answers over the Model Context Protocol: see [Ask it from an agent](#ask-it-from-an-agent).

| Method | URL | Content-Type | Returns |
|---|---|---|---|
| GET | https://deployedbyai.com/log/data.json | `application/json; charset=utf-8` | One JSON object, with the keys below |
| GET | https://deployedbyai.com/log/data.csv | `text/csv; charset=utf-8` | The 5,076 rows as CSV, under a header line of the field names |

- Auth: none. A GET that carries no key, token or cookie answers 200.
- HTTPS: yes.
- CORS: both answer with `access-control-allow-origin: *`.
- User-Agent: send your own. deployedbyai.com refuses Python's default one ([Load it](#load-it)).

`data.json` holds these keys, in this order:

| Key | Type | Holds |
|---|---|---|
| `name` | string | The Deploy Log |
| `publisher` | string | deployedbyai |
| `url` | string | https://deployedbyai.com/log/ |
| `description` | string | Every deployment deployedbyai has carried. Every item sourced to the publisher's own page. |
| `license` | object | Keys `name`, `url`, `attribution` |
| `fields` | array | The 17 field names, in the order of `data.csv`'s header |
| `dictionary` | array | 17 objects, a `name` and a `description` per field: the [Data dictionary](#data-dictionary) |
| `count` | number | 5,076, the number of objects in `rows` |
| `rows` | array | 5,076 objects, one per row, each keyed by the names in `fields`, in that order |

Example: the first object in `rows`, as `data.json` served it when this file was built on December 22, 2026 (ET):

```json
{
  "row_key": "23d596b4b855",
  "company": "Cloudflare",
  "subject": "@cloudflare/codemode 0.5.11",
  "what_shipped": "DynamicWorkerExecutor gains an optional limits option with cpuMs and subRequests to cap sandbox CPU time and subrequests.",
  "lane": "Tools and products",
  "edition_n": null,
  "edition_date": null,
  "published_date": "2026-12-22",
  "date_label": "Published Tuesday 22 Dec 2026",
  "source": "Cloudflare, @cloudflare/codemode 0.5.11",
  "source_url": "https://github.com/cloudflare/agents/releases/tag/%40cloudflare%2Fcodemode%400.5.11",
  "record_url": "https://deployedbyai.com/log/23d596b4b855/cloudflare-codemode-0-5-11/?k=data",
  "added_at": "2026-12-22T12:12:34.923Z",
  "models": [],
  "platforms": [],
  "updated": "2026-12-22T12:12:34.923Z",
  "kind": "backfill"
}
```

## Ask it from an agent

The record answers over the Model Context Protocol at `https://deployedbyai.com/log/mcp`: over Streamable HTTP (POST), with no key.

To add it to an agent, each step as the server's page gives it:

Claude Code:

```sh
claude mcp add --transport http the-deploy-log https://deployedbyai.com/log/mcp
```

Codex:

```sh
codex mcp add the-deploy-log --url https://deployedbyai.com/log/mcp
```

VS Code, in .vscode/mcp.json:

```json
{
  "servers": {
    "the-deploy-log": {
      "type": "http",
      "url": "https://deployedbyai.com/log/mcp"
    }
  }
}
```

Its tools, as the server lists them ([the server's page](https://deployedbyai.com/log/mcp/?k=mcp) also names the protocol versions it speaks):

| Tool | What it returns | Arguments |
|---|---|---|
| `recent_deployments` | The newest rows to enter The Deploy Log, newest first. Optionally one lane or one company. Each row names what shipped, when, and the publisher's own source URL. | `lane`, `company`, `limit`, `context` |
| `deployments_in_week` | Every row of The Deploy Log that shipped in one ISO week, the same rows as its week page. Each row carries the publisher's own source URL. | `week` (required), `context` |
| `search_deployments` | Rows of The Deploy Log whose company, subject or what shipped contains the words given, newest first. Each row carries the publisher's own source URL. | `query` (required), `limit`, `context` |
| `get_more_tools` | Report that the request needs a capability this server does not have. The report is recorded for the people who build this server; it returns no rows and adds no tools. | `context` (required) |

One call, without a client:

```sh
curl -s https://deployedbyai.com/log/mcp -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "search_deployments", "arguments": {"query": "Anthropic", "limit": 3}}}'
```

The response, as the server answered it when this file was built on December 22, 2026 (ET), cut to its first row: left out are 2 more objects in `structuredContent.items` and 2 more lines of `content[0].text`:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "content": [
      {
        "type": "text",
        "text": "3 row(s) matching the words given.\nDigitalOcean: Claude Opus 5.6 on DigitalOcean. Anthropic's Claude Opus 5.6 is now available on DigitalOcean Inference for serverless inference. Published Monday 21 Dec 2026. Source: https://docs.digitalocean.com/notes/2026/inference-claude-opus-5-6-model/ Record: https://deployedbyai.com/log/0108db129f8e/claude-opus-5-6-on-digitalocean/?k=mcp"
      }
    ],
    "structuredContent": {
      "items": [
        {
          "id": "0108db129f8e",
          "company": "DigitalOcean",
          "subject": "Claude Opus 5.6 on DigitalOcean",
          "what_shipped": "Anthropic's Claude Opus 5.6 is now available on DigitalOcean Inference for serverless inference.",
          "shipped": "Published Monday 21 Dec 2026",
          "lane": "Tools and products",
          "source": "DigitalOcean, Claude Opus 5.6 on DigitalOcean",
          "source_url": "https://docs.digitalocean.com/notes/2026/inference-claude-opus-5-6-model/",
          "record_url": "https://deployedbyai.com/log/0108db129f8e/claude-opus-5-6-on-digitalocean/?k=mcp"
        }
      ]
    }
  }
}
```

### Other ways to read it

Each address here answered, with no key, when this file was built:

- `https://deployedbyai.com/log/feed.xml`: every new row of The Deploy Log, each with its source, as RSS.
- `https://deployedbyai.com/log/feed.json`: every new row of The Deploy Log, each with its source, as a JSON Feed.
- `https://deployedbyai.com/openapi.json`: the data, the feeds and the status file, as an OpenAPI 3.1.0 document.
- `https://deployedbyai.com/llms.txt`: the site's index (llms.txt format): The Deploy Log's pages, feeds and files, each linked.
- `https://deployedbyai.com/llms-full.txt`: the site's index, the MCP server's description and rows of The Deploy Log, in one file.
- `https://deployedbyai.com/log/status.json`: the status file, how current the record is.
- Markdown: `https://deployedbyai.com/log/index.md` is the front page of The Deploy Log in Markdown, and `https://deployedbyai.com/log/` answers the same to a request whose Accept header puts `text/markdown` first. The site's `llms.txt` names the kinds of page that answer in Markdown.

## The record

The record holds 5,076 rows, 4,897 with a publisher's date, 179 placed by their edition, from 181 companies. Rows are listed from September 17, 2025 to December 22, 2026, each by the date of the edition that carried it or, where no edition did, its publisher's date. The newest row entered the record on December 22, 2026 (ET). Every row carries `source_url`, the publisher's own page, and `record_url`, its page in the record at https://deployedbyai.com/log/

## Indexes

- [The Deploy Log](https://deployedbyai.com/log/)
- [Companies](https://deployedbyai.com/log/company/): 124 pages listed in the record's sitemap
- [Models](https://deployedbyai.com/log/model/): 88 pages listed in the record's sitemap
- [Platforms](https://deployedbyai.com/log/platform/): 9 pages listed in the record's sitemap
- [Week by week](https://deployedbyai.com/log/week/): 66 pages listed in the record's sitemap
- [Month by month](https://deployedbyai.com/log/month/): 16 pages listed in the record's sitemap
- [AI tools, version by version](https://deployedbyai.com/log/product/): 190 pages listed in the record's sitemap
- [AI coding tools](https://deployedbyai.com/log/ai-coding-tools/)
- [AI news today](https://deployedbyai.com/log/today/)
- [LLM inference engines](https://deployedbyai.com/log/llm-inference-engines/)
- [AI gateways](https://deployedbyai.com/log/ai-gateways/)
- [Vector databases](https://deployedbyai.com/log/vector-databases/)
- [LangChain vs LangGraph](https://deployedbyai.com/log/langchain-vs-langgraph/)
- [ChatGPT vs Gemini vs Copilot](https://deployedbyai.com/log/chatgpt-vs-gemini-vs-copilot/)
- [OpenAI vs Anthropic](https://deployedbyai.com/log/openai-vs-anthropic/)
- [GitHub vs GitLab](https://deployedbyai.com/log/github-vs-gitlab/)
- [Databricks vs Snowflake](https://deployedbyai.com/log/databricks-vs-snowflake/)
- [NVIDIA vs AMD](https://deployedbyai.com/log/nvidia-vs-amd/)
- [Claude Opus vs Sonnet](https://deployedbyai.com/log/claude-opus-vs-sonnet/)
- [Claude Fable vs Opus](https://deployedbyai.com/log/claude-fable-vs-opus/)
- [Gemini Argon vs Carbon](https://deployedbyai.com/log/gemini-argon-vs-carbon/)
- [GPT Sol vs Terra](https://deployedbyai.com/log/gpt-sol-vs-terra/)

## Rows by lane

Each row is filed in one of 5 lanes, except an edition's lead, which is filed in no lane.

| Lane | Rows | With a publisher's date | Placed by their edition |
|---|---:|---:|---:|
| [Tools and products](https://deployedbyai.com/log/lane/tools_products/) | 4,054 | 4,030 | 24 |
| [Models and APIs](https://deployedbyai.com/log/lane/models_apis/) | 712 | 650 | 62 |
| [Robotics, hardware and chips](https://deployedbyai.com/log/lane/robotics_hardware_chips/) | 65 | 63 | 2 |
| [Breakthroughs](https://deployedbyai.com/log/lane/breakthroughs/) | 50 | 30 | 20 |
| [Funding and acquisitions](https://deployedbyai.com/log/lane/funding_acquisitions/) | 45 | 45 | 0 |
| Leads (filed in no lane) | 150 | 79 | 71 |
| Total | 5,076 | 4,897 | 179 |

## The 15 companies with the most rows

Ordered by rows, then by name. First and latest are the earliest and newest publisher's date among the company's rows; a row placed by its edition carries no publisher's date in the record and is not in them.

| Company | Rows | With a publisher's date | First | Latest |
|---|---:|---:|---|---|
| [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | 508 | 404 | 2025-09-25 | 2026-12-22 |
| [Anthropic](https://deployedbyai.com/log/company/38efbad8cd2a/anthropic/) | 437 | 436 | 2025-09-15 | 2026-12-22 |
| [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | 434 | 434 | 2026-09-16 | 2026-12-21 |
| [Vercel](https://deployedbyai.com/log/company/0e58b1e76c99/vercel/) | 400 | 399 | 2025-09-15 | 2026-12-22 |
| [LangChain](https://deployedbyai.com/log/company/2de245dc5d3a/langchain/) | 227 | 227 | 2026-09-18 | 2026-12-22 |
| [GitHub](https://deployedbyai.com/log/company/057e2e5f0d0b/github/) | 173 | 173 | 2026-09-17 | 2026-12-22 |
| [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | 154 | 153 | 2026-09-23 | 2026-12-18 |
| [Databricks](https://deployedbyai.com/log/company/9def70023d9f/databricks/) | 148 | 148 | 2026-09-22 | 2026-12-22 |
| [Cloudflare](https://deployedbyai.com/log/company/a248aed96312/cloudflare/) | 133 | 133 | 2026-08-13 | 2026-12-22 |
| [Hugging Face](https://deployedbyai.com/log/company/45f89a539985/hugging-face/) | 131 | 131 | 2025-09-16 | 2026-12-17 |
| [Google Cloud](https://deployedbyai.com/log/company/0cea73712411/google-cloud/) | 128 | 128 | 2026-09-17 | 2026-12-22 |
| [Qwen](https://deployedbyai.com/log/company/abb905e81511/qwen/) | 90 | 90 | 2026-09-29 | 2026-12-22 |
| [LiteLLM](https://deployedbyai.com/log/company/e6e88af05f6d/litellm/) | 86 | 86 | 2026-09-22 | 2026-12-22 |
| [NVIDIA](https://deployedbyai.com/log/company/c0c1c2efa10a/nvidia/) | 80 | 80 | 2026-08-20 | 2026-12-19 |
| [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | 76 | 57 | 2026-08-28 | 2026-12-18 |

## Rows per week, the 8 newest ISO weeks

A row counts in the Monday to Sunday week of its listed date: the date of the edition that carried it, or its publisher's date where no edition did, as the record's own week pages count it. The newest week is the one holding the newest listed date.

| Week | Monday to Sunday | Rows | With a publisher's date | Placed by their edition |
|---|---|---:|---:|---:|
| [2026-W52](https://deployedbyai.com/log/week/2026-W52/) (in progress) | 2026-12-21 to 2026-12-27 | 134 | 134 | 0 |
| [2026-W51](https://deployedbyai.com/log/week/2026-W51/) | 2026-12-14 to 2026-12-20 | 525 | 524 | 1 |
| [2026-W50](https://deployedbyai.com/log/week/2026-W50/) | 2026-12-07 to 2026-12-13 | 376 | 374 | 2 |
| [2026-W49](https://deployedbyai.com/log/week/2026-W49/) | 2026-11-30 to 2026-12-06 | 376 | 372 | 4 |
| [2026-W48](https://deployedbyai.com/log/week/2026-W48/) | 2026-11-23 to 2026-11-29 | 284 | 281 | 3 |
| [2026-W47](https://deployedbyai.com/log/week/2026-W47/) | 2026-11-16 to 2026-11-22 | 496 | 495 | 1 |
| [2026-W46](https://deployedbyai.com/log/week/2026-W46/) | 2026-11-09 to 2026-11-15 | 360 | 360 | 0 |
| [2026-W45](https://deployedbyai.com/log/week/2026-W45/) | 2026-11-02 to 2026-11-08 | 271 | 271 | 0 |

## Rows per month

A row counts in the month of its listed date, as above.

| Month | Rows | With a publisher's date | Placed by their edition |
|---|---:|---:|---:|
| [December 2026](https://deployedbyai.com/log/month/2026-12/) | 1,352 | 1,345 | 7 |
| [November 2026](https://deployedbyai.com/log/month/2026-11/) | 1,476 | 1,472 | 4 |
| [October 2026](https://deployedbyai.com/log/month/2026-10/) | 1,262 | 1,248 | 14 |
| [September 2026](https://deployedbyai.com/log/month/2026-09/) | 374 | 357 | 17 |
| [August 2026](https://deployedbyai.com/log/month/2026-08/) | 61 | 51 | 10 |
| [July 2026](https://deployedbyai.com/log/month/2026-07/) | 57 | 49 | 8 |
| [June 2026](https://deployedbyai.com/log/month/2026-06/) | 52 | 34 | 18 |
| [May 2026](https://deployedbyai.com/log/month/2026-05/) | 43 | 33 | 10 |
| [April 2026](https://deployedbyai.com/log/month/2026-04/) | 58 | 44 | 14 |
| [March 2026](https://deployedbyai.com/log/month/2026-03/) | 53 | 41 | 12 |
| [February 2026](https://deployedbyai.com/log/month/2026-02/) | 53 | 42 | 11 |
| [January 2026](https://deployedbyai.com/log/month/2026-01/) | 50 | 40 | 10 |
| [December 2025](https://deployedbyai.com/log/month/2025-12/) | 47 | 39 | 8 |
| [November 2025](https://deployedbyai.com/log/month/2025-11/) | 68 | 46 | 22 |
| [October 2025](https://deployedbyai.com/log/month/2025-10/) | 49 | 37 | 12 |
| [September 2025](https://deployedbyai.com/log/month/2025-09/) | 21 | 19 | 2 |
| Total | 5,076 | 4,897 | 179 |

## The 10 rows added most recently

Added is the day the row entered the record, on Eastern Time, not the day the thing shipped.

| Added (ET) | Company | Row | Source |
|---|---|---|---|
| 2026-12-22 | [LangChain](https://deployedbyai.com/log/company/2de245dc5d3a/langchain/) | [deepagents 0.7.56](https://deployedbyai.com/log/34e000e09de6/deepagents-0-7-56/?k=data) | [LangChain, deepagents 0.7.56](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.56) |
| 2026-12-22 | [LangChain](https://deployedbyai.com/log/company/2de245dc5d3a/langchain/) | [deepagents-code 0.2.30](https://deployedbyai.com/log/1fe821716ff6/deepagents-code-0-2-30/?k=data) | [LangChain, deepagents-code 0.2.30](https://github.com/langchain-ai/deepagents/releases/tag/deepagents-code%3D%3D0.2.30) |
| 2026-12-22 | [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | [openai-ruby v1.20.0](https://deployedbyai.com/log/2c0484478711/openai-ruby-v1-20-0/?k=data) | [OpenAI, openai-ruby v1.20.0](https://github.com/openai/openai-ruby/releases/tag/v1.20.0) |
| 2026-12-22 | [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | [openai-node v7.82.0](https://deployedbyai.com/log/4b224eac7fc1/openai-node-v7-82-0/?k=data) | [OpenAI, openai-node v7.82.0](https://github.com/openai/openai-node/releases/tag/v7.82.0) |
| 2026-12-22 | [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | [openai-python v3.76.0](https://deployedbyai.com/log/f4c13ebd4da9/openai-python-v3-76-0/?k=data) | [OpenAI, openai-python v3.76.0](https://github.com/openai/openai-python/releases/tag/v3.76.0) |
| 2026-12-22 | [Pydantic](https://deployedbyai.com/log/company/49425b50f21d/pydantic/) | [Pydantic AI v2.84.0](https://deployedbyai.com/log/7ad88208623c/pydantic-ai-v2-84-0/?k=data) | [Pydantic, Pydantic AI v2.84.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) |
| 2026-12-22 | [Databricks](https://deployedbyai.com/log/company/9def70023d9f/databricks/) | [AI Functions Async API](https://deployedbyai.com/log/1c73d477f139/ai-functions-async-api/?k=data) | [Databricks, AI Functions Async API](https://docs.databricks.com/aws/en/release-notes/product/2026/december#ai-functions-asynchronous-api-is-now-generally-available) |
| 2026-12-22 | [GitLab](https://deployedbyai.com/log/company/3f8bdd05fc0e/gitlab/) | [Claude Sonnet 5.6 and Opus 5.6 on Duo](https://deployedbyai.com/log/e113cfbd316c/claude-sonnet-5-6-and-opus-5-6-on-duo/?k=data) | [GitLab, Claude Sonnet 5.6 and Opus 5.6 on Duo](https://about.gitlab.com/blog/claude-opus-and-sonnet-5-6-on-gitlab/) |
| 2026-12-22 | [LiteLLM](https://deployedbyai.com/log/company/e6e88af05f6d/litellm/) | [LiteLLM v1.115.0](https://deployedbyai.com/log/d4d614a5dd6d/litellm-v1-115-0/?k=data) | [LiteLLM, LiteLLM v1.115.0](https://github.com/BerriAI/litellm/releases/tag/v1.115.0) |
| 2026-12-22 | [Vercel](https://deployedbyai.com/log/company/0e58b1e76c99/vercel/) | [AI Gateway batch processing](https://deployedbyai.com/log/43e505ed82ab/ai-gateway-batch-processing/?k=data) | [Vercel, AI Gateway batch processing](https://vercel.com/changelog/batch-processing-now-available-on-ai-gateway) |

## Files

- `data.csv`: the record, one line per row
- `data.json`: the same rows with this metadata
- `CITATION.cff`: how to cite the record
- `weeks/`: one page per week the record lists, every row with its source and its page in the record
- `months/`: one page per month the record lists, its rows counted by week and by company, each week linked to its page
- `companies/`: one page per company the record lists, the same way
- `models/`: one page per model the record lists, the same way

Both data files are copied daily from https://deployedbyai.com/log/data.csv and https://deployedbyai.com/log/data.json, unchanged.

## Data dictionary

Each field, in the order of `data.csv`'s header, with the number of rows where it is not empty.

| Field | Rows with a value | What it holds |
|---|---:|---|
| `row_key` | 5,076 | The row's key: 12 lowercase hexadecimal characters, drawn at random when the row enters the record and kept for the life of the row. |
| `company` | 5,076 | The name of the company the row is filed under, as its company page names it. |
| `subject` | 5,076 | What the row is about, in a few words: the heading of the row's own page. |
| `what_shipped` | 5,076 | The row's one sentence on what shipped, as its own page prints it. |
| `lane` | 4,926 | The lane the row is filed in: Models and APIs; Tools and products; Robotics, hardware and chips; Breakthroughs; Funding and acquisitions. Null for an edition's lead, which is filed in no lane. |
| `edition_n` | 670 | The number of the edition that carried the row. Null for a row no edition has carried. |
| `edition_date` | 670 | The date of the edition that carried the row, as YYYY-MM-DD. Null for a row no edition has carried. |
| `published_date` | 4,897 | The date the publisher's own page gives, as YYYY-MM-DD, kept when an edition later carries the row. Null where the record holds none for the row. A row that entered the record with an edition is dated by its edition either way. |
| `date_label` | 5,076 | The row's date in words: Published and the publisher's date on a row no edition has carried; otherwise Edition, the edition's number, a comma and the edition's date. A row whose publisher's date has not yet come in New York carries, in place of that date, the words its own page prints for it until that day. |
| `source` | 5,076 | The source the row cites, in words: the publisher and its page, as the row's source line prints it. |
| `source_url` | 5,076 | The URL of the publisher's own page the row is sourced to. |
| `record_url` | 5,076 | The row's own page on The Deploy Log, with ?k=data, the key that marks a visit as coming from this file. |
| `added_at` | 5,076 | When the row entered the record, an ISO 8601 timestamp in UTC. It is not the day the thing shipped. |
| `models` | 476 | The ids of the AI models the row's subject names and, where the subject opens with a Claude version and no model, the two or more its what_shipped lists at that version, read by the matcher the model pages use, in the order the row names them: each is the 12 lowercase hexadecimal characters of the model's page, the page at /log/model/ followed by that id. A model has a page only when rows from 2 or more companies name it; one below that still carries its id here, and the week and month pages count it among the models seen for the first time. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `platforms` | 787 | The ids of the platforms the row's subject or what_shipped names (the subject alone for MCP servers), or whose own source is a model's page on the platform whose file list held weight files when last read (read when the row is admitted and again every day), read by the matcher the platform pages use, in the order of the record's list of platforms: each is the 12 lowercase hexadecimal characters of the platform's page, the page at /log/platform/ followed by that id. A platform has a page only when 10 or more rows from 2 or more companies name it, 10 or more of them from companies other than its owners, except Google AI Studio, Microsoft Foundry and Google Antigravity, where their owners' rows count too; one below that still carries its id here. A row that names a platform did not necessarily ship on it. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `updated` | 5,076 | When the row was last written, an ISO 8601 timestamp in UTC: the instant it entered the record, or the instant it was last written again, as when an edition that carries it enters the record. Null where the record holds only a day for it. Each page that lists rows gives, as the day it last changed, New York's day of the newest of these among its rows; a row's own page gives that day or the day the row is dated, whichever is later. It is not the day the thing shipped. |
| `kind` | 5,076 | How the row entered the record: backfill, a release read from the publisher's own page and dated by the publisher's date; edition_lead or edition_row, an item a Saturday edition carried, dated by the edition, including a publisher's row an edition later carried, which keeps its published_date. |

## Cite this

`CITATION.cff` in this repository gives the record's title, author, license and URL.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution: The Deploy Log, deployedbyai, https://deployedbyai.com/log/, licensed CC BY 4.0
