# The Deploy Log

Every deployment deployedbyai has carried. Every item sourced to the publisher's own page.

## [What shipped in AI, week of December 21, 2026](https://deployedbyai.com/log/week/2026-W52/)

217 rows are listed for December 21 to 27, 2026 in The Deploy Log, from 62 companies. Anthropic shipped the most, 42 rows, then OpenAI with 24. 217 carry a publisher's date and 0 are placed by their edition. The week runs to Sunday, December 27, 2026, and was still in progress when this file was built on December 23, 2026 (ET).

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
| GET | https://deployedbyai.com/log/data.csv | `text/csv; charset=utf-8` | The 5,470 rows as CSV, under a header line of the field names |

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
| `count` | number | 5,470, the number of objects in `rows` |
| `rows` | array | 5,470 objects, one per row, each keyed by the names in `fields`, in that order |

Example: the first object in `rows`, as `data.json` served it when this file was built on December 23, 2026 (ET):

```json
{
  "row_key": "0f130c5db742",
  "company": "Amazon Web Services",
  "subject": "AgentCore third-party guardrails",
  "what_shipped": "Third-party guardrails in Amazon Bedrock AgentCore policy are generally available with five providers: Check Point, Netskope, Rubrik, SentinelOne, and Zscaler.",
  "lane": "Models and APIs",
  "edition_n": null,
  "edition_date": null,
  "published_date": "2026-12-23",
  "date_label": "Published Wednesday 23 Dec 2026",
  "source": "Amazon Web Services, AgentCore third-party guardrails",
  "source_url": "https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/",
  "record_url": "https://deployedbyai.com/log/0f130c5db742/agentcore-third-party-guardrails/?k=data",
  "added_at": "2026-12-24T02:13:22.653Z",
  "models": [],
  "platforms": [
    "d93c653c997c"
  ],
  "updated": "2026-12-24T02:13:22.653Z",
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
| `recent_deployments` | The newest rows to enter The Deploy Log, newest first. Optionally one lane or one company. A release first read more than 3 days after its publisher's date is left out unless you name its company. Each row names what shipped, when, and the publisher's own source URL. | `lane`, `company`, `limit`, `context` |
| `deployments_in_week` | Every row of The Deploy Log that shipped in one ISO week, the same rows as its week page. Each row carries the publisher's own source URL. | `week` (required), `context` |
| `search_deployments` | Rows of The Deploy Log whose company, subject or what shipped contains the words given, newest first. Each row carries the publisher's own source URL. | `query` (required), `limit`, `context` |
| `get_more_tools` | Report that the request needs a capability this server does not have. The report is recorded for the people who build this server; it returns no rows and adds no tools. | `context` (required) |

One call, without a client:

```sh
curl -s https://deployedbyai.com/log/mcp -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "search_deployments", "arguments": {"query": "Anthropic", "limit": 3}}}'
```

The response, as the server answered it when this file was built on December 23, 2026 (ET), cut to its first row: left out are 2 more objects in `structuredContent.items` and 2 more lines of `content[0].text`:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "content": [
      {
        "type": "text",
        "text": "3 row(s) matching the words given.\nRuflo: ruflo v3.84.0. ruflo v3.84.0 records init-written files in an install manifest so cleanup removes only those, and counts Anthropic prompt-cache tokens in agent_execute. Published Sunday 6 Dec 2026. Source: https://github.com/ruvnet/ruflo/releases/tag/v3.84.0 Record: https://deployedbyai.com/log/fcd33a115ac9/ruflo-v3-84-0/?k=mcp"
      }
    ],
    "structuredContent": {
      "items": [
        {
          "id": "fcd33a115ac9",
          "company": "Ruflo",
          "subject": "ruflo v3.84.0",
          "what_shipped": "ruflo v3.84.0 records init-written files in an install manifest so cleanup removes only those, and counts Anthropic prompt-cache tokens in agent_execute.",
          "shipped": "Published Sunday 6 Dec 2026",
          "lane": "Tools and products",
          "source": "Ruflo, ruflo v3.84.0",
          "source_url": "https://github.com/ruvnet/ruflo/releases/tag/v3.84.0",
          "record_url": "https://deployedbyai.com/log/fcd33a115ac9/ruflo-v3-84-0/?k=mcp"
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

The record holds 5,470 rows, 5,464 with a publisher's date, 6 placed by their edition, from 210 companies. Rows are listed from December 7, 2022 to December 23, 2026, each by the date of the edition that carried it or, where no edition did, its publisher's date. The newest row entered the record on December 23, 2026 (ET). Every row carries `source_url`, the publisher's own page, and `record_url`, its page in the record at https://deployedbyai.com/log/

## Indexes

- [The Deploy Log](https://deployedbyai.com/log/)
- [Companies](https://deployedbyai.com/log/company/): 144 pages listed in the record's sitemap
- [Models](https://deployedbyai.com/log/model/): 88 pages listed in the record's sitemap
- [Platforms](https://deployedbyai.com/log/platform/): 10 pages listed in the record's sitemap
- [Week by week](https://deployedbyai.com/log/week/): 66 pages listed in the record's sitemap
- [Month by month](https://deployedbyai.com/log/month/): 16 pages listed in the record's sitemap
- [AI tools, version by version](https://deployedbyai.com/log/product/): 213 pages listed in the record's sitemap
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
| [Tools and products](https://deployedbyai.com/log/lane/tools_products/) | 4,451 | 4,450 | 1 |
| [Models and APIs](https://deployedbyai.com/log/lane/models_apis/) | 717 | 713 | 4 |
| [Robotics, hardware and chips](https://deployedbyai.com/log/lane/robotics_hardware_chips/) | 60 | 60 | 0 |
| [Breakthroughs](https://deployedbyai.com/log/lane/breakthroughs/) | 50 | 50 | 0 |
| [Funding and acquisitions](https://deployedbyai.com/log/lane/funding_acquisitions/) | 45 | 45 | 0 |
| Leads (filed in no lane) | 147 | 146 | 1 |
| Total | 5,470 | 5,464 | 6 |

## The 15 companies with the most rows

Ordered by rows, then by name. First and latest are the earliest and newest publisher's date among the company's rows; a row placed by its edition carries no publisher's date in the record and is not in them.

| Company | Rows | With a publisher's date | First | Latest |
|---|---:|---:|---|---|
| [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | 535 | 535 | 2025-09-15 | 2026-12-23 |
| [Anthropic](https://deployedbyai.com/log/company/38efbad8cd2a/anthropic/) | 473 | 472 | 2025-09-15 | 2026-12-22 |
| [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | 440 | 440 | 2026-09-16 | 2026-12-23 |
| [Vercel](https://deployedbyai.com/log/company/0e58b1e76c99/vercel/) | 402 | 402 | 2025-09-15 | 2026-12-23 |
| [LangChain](https://deployedbyai.com/log/company/2de245dc5d3a/langchain/) | 231 | 231 | 2025-04-22 | 2026-12-22 |
| [GitHub](https://deployedbyai.com/log/company/057e2e5f0d0b/github/) | 178 | 178 | 2026-09-17 | 2026-12-22 |
| [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | 159 | 159 | 2026-09-02 | 2026-12-18 |
| [Databricks](https://deployedbyai.com/log/company/9def70023d9f/databricks/) | 148 | 148 | 2026-09-22 | 2026-12-22 |
| [Cloudflare](https://deployedbyai.com/log/company/a248aed96312/cloudflare/) | 136 | 136 | 2026-08-13 | 2026-12-22 |
| [Hugging Face](https://deployedbyai.com/log/company/45f89a539985/hugging-face/) | 131 | 131 | 2025-09-16 | 2026-12-17 |
| [Google Cloud](https://deployedbyai.com/log/company/0cea73712411/google-cloud/) | 128 | 128 | 2026-09-17 | 2026-12-23 |
| [Qwen](https://deployedbyai.com/log/company/abb905e81511/qwen/) | 101 | 101 | 2026-09-29 | 2026-12-22 |
| [LiteLLM](https://deployedbyai.com/log/company/e6e88af05f6d/litellm/) | 88 | 88 | 2026-09-22 | 2026-12-23 |
| [NVIDIA](https://deployedbyai.com/log/company/c0c1c2efa10a/nvidia/) | 78 | 78 | 2026-08-20 | 2026-12-19 |
| [OpenRouter](https://deployedbyai.com/log/company/2cc19bb941af/openrouter/) | 75 | 75 | 2026-08-06 | 2026-12-21 |

## Rows per week, the 8 newest ISO weeks

A row counts in the Monday to Sunday week of its listed date: the date of the edition that carried it, or its publisher's date where no edition did, as the record's own week pages count it. The newest week is the one holding the newest listed date.

| Week | Monday to Sunday | Rows | With a publisher's date | Placed by their edition |
|---|---|---:|---:|---:|
| [2026-W52](https://deployedbyai.com/log/week/2026-W52/) (in progress) | 2026-12-21 to 2026-12-27 | 217 | 217 | 0 |
| [2026-W51](https://deployedbyai.com/log/week/2026-W51/) | 2026-12-14 to 2026-12-20 | 626 | 626 | 0 |
| [2026-W50](https://deployedbyai.com/log/week/2026-W50/) | 2026-12-07 to 2026-12-13 | 523 | 523 | 0 |
| [2026-W49](https://deployedbyai.com/log/week/2026-W49/) | 2026-11-30 to 2026-12-06 | 449 | 449 | 0 |
| [2026-W48](https://deployedbyai.com/log/week/2026-W48/) | 2026-11-23 to 2026-11-29 | 287 | 287 | 0 |
| [2026-W47](https://deployedbyai.com/log/week/2026-W47/) | 2026-11-16 to 2026-11-22 | 491 | 491 | 0 |
| [2026-W46](https://deployedbyai.com/log/week/2026-W46/) | 2026-11-09 to 2026-11-15 | 358 | 358 | 0 |
| [2026-W45](https://deployedbyai.com/log/week/2026-W45/) | 2026-11-02 to 2026-11-08 | 267 | 267 | 0 |

## Rows per month

A row counts in the month of its listed date, as above.

| Month | Rows | With a publisher's date | Placed by their edition |
|---|---:|---:|---:|
| [December 2026](https://deployedbyai.com/log/month/2026-12/) | 1,755 | 1,755 | 0 |
| [November 2026](https://deployedbyai.com/log/month/2026-11/) | 1,469 | 1,469 | 0 |
| [October 2026](https://deployedbyai.com/log/month/2026-10/) | 1,237 | 1,236 | 1 |
| [September 2026](https://deployedbyai.com/log/month/2026-09/) | 371 | 368 | 3 |
| [August 2026](https://deployedbyai.com/log/month/2026-08/) | 65 | 65 | 0 |
| [July 2026](https://deployedbyai.com/log/month/2026-07/) | 57 | 57 | 0 |
| [June 2026](https://deployedbyai.com/log/month/2026-06/) | 52 | 52 | 0 |
| [May 2026](https://deployedbyai.com/log/month/2026-05/) | 44 | 43 | 1 |
| [April 2026](https://deployedbyai.com/log/month/2026-04/) | 58 | 58 | 0 |
| [March 2026](https://deployedbyai.com/log/month/2026-03/) | 53 | 53 | 0 |
| [February 2026](https://deployedbyai.com/log/month/2026-02/) | 53 | 53 | 0 |
| [January 2026](https://deployedbyai.com/log/month/2026-01/) | 50 | 50 | 0 |
| [December 2025](https://deployedbyai.com/log/month/2025-12/) | 46 | 45 | 1 |
| [November 2025](https://deployedbyai.com/log/month/2025-11/) | 65 | 65 | 0 |
| [October 2025](https://deployedbyai.com/log/month/2025-10/) | 47 | 47 | 0 |
| [September 2025](https://deployedbyai.com/log/month/2025-09/) | 20 | 20 | 0 |
| July 2025 | 2 | 2 | 0 |
| June 2025 | 1 | 1 | 0 |
| May 2025 | 2 | 2 | 0 |
| April 2025 | 2 | 2 | 0 |
| March 2025 | 5 | 5 | 0 |
| February 2025 | 2 | 2 | 0 |
| January 2025 | 1 | 1 | 0 |
| December 2024 | 1 | 1 | 0 |
| November 2024 | 1 | 1 | 0 |
| September 2024 | 1 | 1 | 0 |
| July 2024 | 1 | 1 | 0 |
| June 2024 | 1 | 1 | 0 |
| May 2024 | 1 | 1 | 0 |
| March 2024 | 1 | 1 | 0 |
| July 2023 | 3 | 3 | 0 |
| March 2023 | 1 | 1 | 0 |
| February 2023 | 1 | 1 | 0 |
| December 2022 | 1 | 1 | 0 |
| Total | 5,470 | 5,464 | 6 |

## The 10 rows added most recently

Added is the day the row entered the record, on Eastern Time, not the day the thing shipped.

| Added (ET) | Company | Row | Source |
|---|---|---|---|
| 2026-12-23 | [HeyGen](https://deployedbyai.com/log/company/a6c983111408/heygen/) | [HyperFrames v0.10.67](https://deployedbyai.com/log/ccec8c4a70f8/hyperframes-v0-10-67/?k=data) | [HeyGen, HyperFrames v0.10.67](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.67) |
| 2026-12-23 | [Graphify](https://deployedbyai.com/log/company/8db75ed712cf/graphify/) | [Graphify 0.9.133](https://deployedbyai.com/log/a539cfc52501/graphify-0-9-133/?k=data) | [Graphify, Graphify 0.9.133](https://github.com/Graphify-Labs/graphify/releases/tag/v0.9.133) |
| 2026-12-23 | [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | [AgentCore third-party guardrails](https://deployedbyai.com/log/0f130c5db742/agentcore-third-party-guardrails/?k=data) | [Amazon Web Services, AgentCore third-party guardrails](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/) |
| 2026-12-23 | [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | [ChatGPT and Codex sound generation](https://deployedbyai.com/log/4d37cf7613f4/chatgpt-and-codex-sound-generation/?k=data) | [OpenAI, ChatGPT and Codex sound generation](https://help.openai.com/en/articles/6825453-chatgpt-release-notes#:~:text=December%2023%2C%202026,Add%20sound%20to%20your%20projects%20in%20ChatGPT%20and%20Codex) |
| 2026-12-23 | nanobot | [nanobot v0.5.0](https://deployedbyai.com/log/1091ffbf7433/nanobot-v0-5-0/?k=data) | [nanobot, nanobot v0.5.0](https://github.com/HKUDS/nanobot/releases/tag/v0.5.0) |
| 2026-12-23 | [claude-mem](https://deployedbyai.com/log/company/ea9b3a5b15df/claude-mem/) | [claude-mem v17.15.2](https://deployedbyai.com/log/86b2397d0ad6/claude-mem-v17-15-2/?k=data) | [claude-mem, claude-mem v17.15.2](https://github.com/thedotmack/claude-mem/releases/tag/v17.15.2) |
| 2026-12-23 | nanobot | [nanobot v0.5.1](https://deployedbyai.com/log/d30d93cdfec5/nanobot-v0-5-1/?k=data) | [nanobot, nanobot v0.5.1](https://github.com/HKUDS/nanobot/releases/tag/v0.5.1) |
| 2026-12-23 | [claude-mem](https://deployedbyai.com/log/company/ea9b3a5b15df/claude-mem/) | [claude-mem v17.15.1](https://deployedbyai.com/log/a0d08db6e396/claude-mem-v17-15-1/?k=data) | [claude-mem, claude-mem v17.15.1](https://github.com/thedotmack/claude-mem/releases/tag/v17.15.1) |
| 2026-12-23 | [claude-mem](https://deployedbyai.com/log/company/ea9b3a5b15df/claude-mem/) | [claude-mem v17.15.0](https://deployedbyai.com/log/eb7c410d3fbd/claude-mem-v17-15-0/?k=data) | [claude-mem, claude-mem v17.15.0](https://github.com/thedotmack/claude-mem/releases/tag/v17.15.0) |
| 2026-12-23 | [claude-mem](https://deployedbyai.com/log/company/ea9b3a5b15df/claude-mem/) | [claude-mem v17.12.0](https://deployedbyai.com/log/5be9a9d2f656/claude-mem-v17-12-0/?k=data) | [claude-mem, claude-mem v17.12.0](https://github.com/thedotmack/claude-mem/releases/tag/v17.12.0) |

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
| `row_key` | 5,470 | The row's key: 12 lowercase hexadecimal characters, drawn at random when the row enters the record and kept for the life of the row. |
| `company` | 5,470 | The name of the company the row is filed under, as its company page names it. |
| `subject` | 5,470 | What the row is about, in a few words: the heading of the row's own page. |
| `what_shipped` | 5,470 | The row's one sentence on what shipped, as its own page prints it. |
| `lane` | 5,323 | The lane the row is filed in: Models and APIs; Tools and products; Robotics, hardware and chips; Breakthroughs; Funding and acquisitions. Null for an edition's lead, which is filed in no lane. |
| `edition_n` | 662 | The number of the edition that carried the row. Null for a row no edition has carried. |
| `edition_date` | 662 | The date of the edition that carried the row, as YYYY-MM-DD. Null for a row no edition has carried. |
| `published_date` | 5,464 | The date the publisher's own page gives, as YYYY-MM-DD, kept when an edition later carries the row. Null where the record holds none for the row. A row that entered the record with an edition is dated by its edition either way. |
| `date_label` | 5,470 | The row's date in words: Published and the publisher's date on a row no edition has carried; otherwise Edition, the edition's number, a comma and the edition's date. A row whose publisher's date has not yet come in New York carries, in place of that date, the words its own page prints for it until that day. |
| `source` | 5,470 | The source the row cites, in words: the publisher and its page, as the row's source line prints it. |
| `source_url` | 5,470 | The URL of the publisher's own page the row is sourced to. |
| `record_url` | 5,470 | The row's own page on The Deploy Log, with ?k=data, the key that marks a visit as coming from this file. |
| `added_at` | 5,470 | When the row entered the record, an ISO 8601 timestamp in UTC. It is not the day the thing shipped. |
| `models` | 480 | The ids of the AI models the row's subject names and, where the subject opens with a Claude version and no model, the two or more its what_shipped lists at that version, read by the matcher the model pages use, in the order the row names them: each is the 12 lowercase hexadecimal characters of the model's page, the page at /log/model/ followed by that id. A model has a page only when rows from 2 or more companies name it; one below that still carries its id here, and the week and month pages count it among the models seen for the first time. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `platforms` | 813 | The ids of the platforms the row's subject or what_shipped names (the subject alone for MCP servers), or whose own source is a model's page on the platform whose file list held weight files when last read (read when the row is admitted and again every day), read by the matcher the platform pages use, in the order of the record's list of platforms: each is the 12 lowercase hexadecimal characters of the platform's page, the page at /log/platform/ followed by that id. A platform has a page only when 10 or more rows from 2 or more companies name it, 10 or more of them from companies other than its owners, except Google AI Studio, Microsoft Foundry and Google Antigravity, where their owners' rows count too; one below that still carries its id here. A row that names a platform did not necessarily ship on it. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `updated` | 5,470 | When the row was last written, an ISO 8601 timestamp in UTC: the instant it entered the record, or the instant it was last written again, as when an edition that carries it enters the record. Null where the record holds only a day for it. Each page that lists rows gives, as the day it last changed, New York's day of the newest of these among its rows; a row's own page gives that day or the day the row is dated, whichever is later. It is not the day the thing shipped. |
| `kind` | 5,470 | How the row entered the record: backfill, a release read from the publisher's own page and dated by the publisher's date; edition_lead or edition_row, an item a Saturday edition carried, dated by the edition, including a publisher's row an edition later carried, which keeps its published_date. |

## Cite this

`CITATION.cff` in this repository gives the record's title, author, license and URL.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution: The Deploy Log, deployedbyai, https://deployedbyai.com/log/, licensed CC BY 4.0
