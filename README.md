# The Deploy Log

Every deployment deployedbyai has carried. Every item sourced to the publisher's own page.

## [What shipped in AI, week of November 30, 2026](https://deployedbyai.com/log/week/2026-W49/)

258 rows are listed for November 30 to December 6, 2026 in The Deploy Log, from 73 companies. OpenAI shipped the most, 31 rows, then Anthropic with 28. 258 carry a publisher's date and 0 are placed by their edition. The week runs to Sunday, December 6, 2026, and was still in progress when this file was built on December 3, 2026 (ET).

Every row of this week, with its source: [weeks/2026-W49.md](weeks/2026-W49.md). The record [week by week](weeks/README.md), [company by company](companies/README.md) and [model by model](models/README.md).

## Load it

deployedbyai.com refuses a request that carries Python's default User-Agent, which `pandas.read_csv` sends by default, so the Python example reads this repository's copy, refreshed daily.

```sh
curl -sO https://deployedbyai.com/log/data.csv
```

```python
import pandas as pd

rows = pd.read_csv("https://raw.githubusercontent.com/dotcomjack/the-deploy-log/main/data.csv")
```

The newest dated release, [2026-12-03](https://github.com/dotcomjack/the-deploy-log/releases/tag/2026-12-03), carries `data.csv` and `data.json` as files; every release is at https://github.com/dotcomjack/the-deploy-log/releases

## API

Two GET endpoints return the whole record, every row in one response. A row's fields are described in the [Data dictionary](#data-dictionary). The record also answers over the Model Context Protocol: see [Ask it from an agent](#ask-it-from-an-agent).

| Method | URL | Content-Type | Returns |
|---|---|---|---|
| GET | https://deployedbyai.com/log/data.json | `application/json; charset=utf-8` | One JSON object, with the keys below |
| GET | https://deployedbyai.com/log/data.csv | `text/csv; charset=utf-8` | The 3,896 rows as CSV, under a header line of the field names |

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
| `count` | number | 3,896, the number of objects in `rows` |
| `rows` | array | 3,896 objects, one per row, each keyed by the names in `fields`, in that order |

Example: the first object in `rows` whose publisher's date has come in New York, as `data.json` served it when this file was built on December 3, 2026 (ET). A string longer than 160 characters is cut here and ends in `...`:

```json
{
  "row_key": "6dddc8ebb816",
  "company": "AG-UI",
  "subject": "AG-UI cloudflare-agents",
  "what_shipped": "@ag-ui/cloudflare-agents 0.2.0 adds approvalValues with run.approvalValue(toolCallId), one-at-a-time approval claiming, and records {} initial state; approvals...",
  "lane": "Tools and products",
  "edition_n": null,
  "edition_date": null,
  "published_date": "2026-12-03",
  "date_label": "Published Thursday 3 Dec 2026",
  "source": "AG-UI, AG-UI cloudflare-agents",
  "source_url": "https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-03",
  "record_url": "https://deployedbyai.com/log/6dddc8ebb816/ag-ui-cloudflare-agents/?k=data",
  "added_at": "2026-12-03T19:12:15.970Z",
  "models": [],
  "platforms": [],
  "updated": "2026-12-03T19:12:15.970Z",
  "kind": "backfill"
}
```

## Ask it from an agent

The record answers over the Model Context Protocol at `https://deployedbyai.com/log/mcp`: read only, over Streamable HTTP (POST), with no key. Its tools, as the server lists them ([the server's page](https://deployedbyai.com/log/mcp/?k=mcp) also names the protocol versions it speaks):

| Tool | What it returns | Arguments |
|---|---|---|
| `recent_deployments` | The newest rows to enter The Deploy Log, newest first. Optionally one lane or one company. Each row names what shipped, when, and the publisher's own source URL. | `lane`, `company`, `limit` |
| `deployments_in_week` | Every row of The Deploy Log that shipped in one ISO week, the same rows as its week page. Each row carries the publisher's own source URL. | `week` (required) |
| `search_deployments` | Rows of The Deploy Log whose company, subject or what shipped contains the words given, newest first. Each row carries the publisher's own source URL. | `query` (required), `limit` |

One call, without a client:

```sh
curl -s https://deployedbyai.com/log/mcp -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "search_deployments", "arguments": {"query": "OpenAI", "limit": 3}}}'
```

The response, as the server answered it when this file was built on December 3, 2026 (ET), cut to its first row: left out are 2 more objects in `structuredContent.items` and 2 more lines of `content[0].text`:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "content": [
      {
        "type": "text",
        "text": "3 row(s) matching the words given.\nLangChain: langchain-openai 1.8.6. langchain-openai 1.8.6 keeps the structured output refusal check in the parser step and refreshes model profile data with prompt-cache policies. Published Thursday 3 Dec 2026. Source: https://github.com/langchain-ai/langchain/releases/tag/langchain-openai%3D%3D1.8.6 Record: https://deployedbyai.com/log/8bc01b3570bd/langchain-openai-1-8-6/?k=mcp"
      }
    ],
    "structuredContent": {
      "items": [
        {
          "id": "8bc01b3570bd",
          "company": "LangChain",
          "subject": "langchain-openai 1.8.6",
          "what_shipped": "langchain-openai 1.8.6 keeps the structured output refusal check in the parser step and refreshes model profile data with prompt-cache policies.",
          "shipped": "Published Thursday 3 Dec 2026",
          "lane": "Tools and products",
          "source": "LangChain, langchain-openai 1.8.6",
          "source_url": "https://github.com/langchain-ai/langchain/releases/tag/langchain-openai%3D%3D1.8.6",
          "record_url": "https://deployedbyai.com/log/8bc01b3570bd/langchain-openai-1-8-6/?k=mcp"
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

The record holds 3,896 rows, 3,321 with a publisher's date, 575 placed by their edition, from 171 companies. Rows are listed from September 17, 2025 to December 3, 2026, each by the date of the edition that carried it or, where no edition did, its publisher's date. 1 row carries a publisher's date that has not yet come in New York, and is listed from that day. The newest row entered the record on December 3, 2026 (ET). Every row carries `source_url`, the publisher's own page, and `record_url`, its page in the record at https://deployedbyai.com/log/

## Indexes

- [The Deploy Log](https://deployedbyai.com/log/)
- [Companies](https://deployedbyai.com/log/company/): 116 pages listed in the record's sitemap
- [Models](https://deployedbyai.com/log/model/): 64 pages listed in the record's sitemap
- [Platforms](https://deployedbyai.com/log/platform/): 8 pages listed in the record's sitemap
- [Week by week](https://deployedbyai.com/log/week/): 63 pages listed in the record's sitemap
- [Month by month](https://deployedbyai.com/log/month/): 16 pages listed in the record's sitemap
- [AI tools, version by version](https://deployedbyai.com/log/product/): 165 pages listed in the record's sitemap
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
| [Tools and products](https://deployedbyai.com/log/lane/tools_products/) | 3,045 | 2,791 | 254 |
| [Models and APIs](https://deployedbyai.com/log/lane/models_apis/) | 560 | 413 | 147 |
| [Robotics, hardware and chips](https://deployedbyai.com/log/lane/robotics_hardware_chips/) | 60 | 45 | 15 |
| [Breakthroughs](https://deployedbyai.com/log/lane/breakthroughs/) | 49 | 27 | 22 |
| [Funding and acquisitions](https://deployedbyai.com/log/lane/funding_acquisitions/) | 39 | 39 | 0 |
| Leads (filed in no lane) | 143 | 6 | 137 |
| Total | 3,896 | 3,321 | 575 |

## The 16 companies with the most rows

Ordered by rows, then by name. First and latest are the earliest and newest publisher's date among the company's rows; a row placed by its edition carries no publisher's date in the record and is not in them.

| Company | Rows | With a publisher's date | First | Latest |
|---|---:|---:|---|---|
| [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | 393 | 283 | 2025-09-25 | 2026-12-03 |
| [Vercel](https://deployedbyai.com/log/company/0e58b1e76c99/vercel/) | 359 | 158 | 2025-09-18 | 2026-12-03 |
| [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | 356 | 347 | 2026-09-16 | 2026-12-03 |
| [Anthropic](https://deployedbyai.com/log/company/38efbad8cd2a/anthropic/) | 301 | 256 | 2025-10-16 | 2026-12-03 |
| [LangChain](https://deployedbyai.com/log/company/2de245dc5d3a/langchain/) | 150 | 149 | 2026-09-20 | 2026-12-03 |
| [GitHub](https://deployedbyai.com/log/company/057e2e5f0d0b/github/) | 141 | 128 | 2026-09-17 | 2026-12-03 |
| [Hugging Face](https://deployedbyai.com/log/company/45f89a539985/hugging-face/) | 116 | 66 | 2025-09-17 | 2026-12-02 |
| [Databricks](https://deployedbyai.com/log/company/9def70023d9f/databricks/) | 109 | 109 | 2026-09-22 | 2026-12-03 |
| [Google Cloud](https://deployedbyai.com/log/company/0cea73712411/google-cloud/) | 104 | 104 | 2026-09-17 | 2026-12-02 |
| [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | 100 | 89 | 2026-09-23 | 2026-12-03 |
| [Cloudflare](https://deployedbyai.com/log/company/a248aed96312/cloudflare/) | 84 | 75 | 2026-08-13 | 2026-12-02 |
| [NVIDIA](https://deployedbyai.com/log/company/c0c1c2efa10a/nvidia/) | 67 | 61 | 2026-08-20 | 2026-12-02 |
| [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | 63 | 48 | 2026-08-28 | 2026-12-03 |
| [LiteLLM](https://deployedbyai.com/log/company/e6e88af05f6d/litellm/) | 57 | 57 | 2026-09-22 | 2026-12-03 |
| [OpenRouter](https://deployedbyai.com/log/company/2cc19bb941af/openrouter/) | 57 | 57 | 2026-09-25 | 2026-12-03 |
| [Qwen](https://deployedbyai.com/log/company/abb905e81511/qwen/) | 57 | 57 | 2026-09-29 | 2026-12-03 |

## Rows per week, the 8 newest ISO weeks

A row counts in the Monday to Sunday week of its listed date: the date of the edition that carried it, or its publisher's date where no edition did, as the record's own week pages count it. The newest week is the one holding the newest listed date.

| Week | Monday to Sunday | Rows | With a publisher's date | Placed by their edition |
|---|---|---:|---:|---:|
| [2026-W49](https://deployedbyai.com/log/week/2026-W49/) (in progress) | 2026-11-30 to 2026-12-06 | 258 | 258 | 0 |
| [2026-W48](https://deployedbyai.com/log/week/2026-W48/) | 2026-11-23 to 2026-11-29 | 272 | 264 | 8 |
| [2026-W47](https://deployedbyai.com/log/week/2026-W47/) | 2026-11-16 to 2026-11-22 | 486 | 478 | 8 |
| [2026-W46](https://deployedbyai.com/log/week/2026-W46/) | 2026-11-09 to 2026-11-15 | 361 | 355 | 6 |
| [2026-W45](https://deployedbyai.com/log/week/2026-W45/) | 2026-11-02 to 2026-11-08 | 267 | 262 | 5 |
| [2026-W44](https://deployedbyai.com/log/week/2026-W44/) | 2026-10-26 to 2026-11-01 | 246 | 239 | 7 |
| [2026-W43](https://deployedbyai.com/log/week/2026-W43/) | 2026-10-19 to 2026-10-25 | 319 | 313 | 6 |
| [2026-W42](https://deployedbyai.com/log/week/2026-W42/) | 2026-10-12 to 2026-10-18 | 297 | 285 | 12 |

## Rows per month

A row counts in the month of its listed date, as above.

| Month | Rows | With a publisher's date | Placed by their edition |
|---|---:|---:|---:|
| [December 2026](https://deployedbyai.com/log/month/2026-12/) | 206 | 206 | 0 |
| [November 2026](https://deployedbyai.com/log/month/2026-11/) | 1,444 | 1,417 | 27 |
| [October 2026](https://deployedbyai.com/log/month/2026-10/) | 1,262 | 1,199 | 63 |
| [September 2026](https://deployedbyai.com/log/month/2026-09/) | 373 | 325 | 48 |
| [August 2026](https://deployedbyai.com/log/month/2026-08/) | 60 | 18 | 42 |
| [July 2026](https://deployedbyai.com/log/month/2026-07/) | 57 | 14 | 43 |
| [June 2026](https://deployedbyai.com/log/month/2026-06/) | 52 | 11 | 41 |
| [May 2026](https://deployedbyai.com/log/month/2026-05/) | 43 | 15 | 28 |
| [April 2026](https://deployedbyai.com/log/month/2026-04/) | 58 | 20 | 38 |
| [March 2026](https://deployedbyai.com/log/month/2026-03/) | 53 | 18 | 35 |
| [February 2026](https://deployedbyai.com/log/month/2026-02/) | 53 | 7 | 46 |
| [January 2026](https://deployedbyai.com/log/month/2026-01/) | 50 | 16 | 34 |
| [December 2025](https://deployedbyai.com/log/month/2025-12/) | 47 | 14 | 33 |
| [November 2025](https://deployedbyai.com/log/month/2025-11/) | 68 | 14 | 54 |
| [October 2025](https://deployedbyai.com/log/month/2025-10/) | 49 | 19 | 30 |
| [September 2025](https://deployedbyai.com/log/month/2025-09/) | 21 | 8 | 13 |
| Total | 3,896 | 3,321 | 575 |

## The 10 rows added most recently

Added is the day the row entered the record, on Eastern Time, not the day the thing shipped.

| Added (ET) | Company | Row | Source |
|---|---|---|---|
| 2026-12-03 | [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | [mcp-toolbox v1.19.0](https://deployedbyai.com/log/db99ed8f76d9/mcp-toolbox-v1-19-0/?k=data) | [Google, mcp-toolbox v1.19.0](https://github.com/googleapis/mcp-toolbox/releases/tag/v1.19.0) |
| 2026-12-03 | [CrewAI](https://deployedbyai.com/log/company/ba61ca23a00b/crewai/) | [CrewAI 1.15.49](https://deployedbyai.com/log/1a5739f33214/crewai-1-15-49/?k=data) | [CrewAI, CrewAI 1.15.49](https://github.com/crewAIInc/crewAI/releases/tag/1.15.49) |
| 2026-12-03 | [CopilotKit](https://deployedbyai.com/log/company/a8c76e2769ad/copilotkit/) | [CopilotKit Svelte SDK 0.1.1](https://deployedbyai.com/log/7e29c9dd4d90/copilotkit-svelte-sdk-0-1-1/?k=data) | [CopilotKit, CopilotKit Svelte SDK 0.1.1](https://github.com/CopilotKit/CopilotKit/releases/tag/svelte%2Fv0.1.1) |
| 2026-12-03 | UiPath | [UiPath Q3 FY2027 results](https://deployedbyai.com/log/e45c0b8854fd/uipath-q3-fy2027-results/?k=data) | [UiPath, UiPath Q3 FY2027 results](https://www.sec.gov/Archives/edgar/data/1734722/000173472226000053/path-20261031xex991.htm) |
| 2026-12-03 | [Databricks](https://deployedbyai.com/log/company/9def70023d9f/databricks/) | [Copilot on Unity Gateway](https://deployedbyai.com/log/4bc9c5916af8/copilot-on-unity-gateway/?k=data) | [Databricks, Copilot on Unity Gateway](https://docs.databricks.com/aws/en/release-notes/product/2026/december#use-github-copilot-subscriptions-and-the-copilot-app-with-unity-gateway) |
| 2026-12-03 | [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | [Google Meet video recaps](https://deployedbyai.com/log/0af6965b11ca/google-meet-video-recaps/?k=data) | [Google Workspace, Google Meet video recaps](http://workspaceupdates.googleblog.com/2026/12/catch-up-on-missed-meetings-with-video-recaps-in-Google-Meet.html) |
| 2026-12-03 | [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | [Gemini 4 Live Translate](https://deployedbyai.com/log/eaf4c6b937df/gemini-4-live-translate/?k=data) | [Google Workspace, Gemini 4 Live Translate](http://workspaceupdates.googleblog.com/2026/12/faster-more-accurate-real-time-speech-translation-in-Google-Meet-with-Gemini-4-Live-Translate.html) |
| 2026-12-03 | [Vercel](https://deployedbyai.com/log/company/0e58b1e76c99/vercel/) | [AI SDK 7.1](https://deployedbyai.com/log/4f58c56852c7/ai-sdk-7-1/?k=data) | [Vercel, AI SDK 7.1](https://vercel.com/blog/ai-sdk-7-1) |
| 2026-12-03 | [Anthropic](https://deployedbyai.com/log/company/38efbad8cd2a/anthropic/) | [Claude Code v2.1.336](https://deployedbyai.com/log/a78d3fd4cd0b/claude-code-v2-1-336/?k=data) | [Anthropic, Claude Code v2.1.336](https://github.com/anthropics/claude-code/releases/tag/v2.1.336) |
| 2026-12-03 | [Anthropic](https://deployedbyai.com/log/company/38efbad8cd2a/anthropic/) | [claude-agent-sdk-typescript v0.3.336](https://deployedbyai.com/log/9c1a2c1e32db/claude-agent-sdk-typescript-v0-3-336/?k=data) | [Anthropic, claude-agent-sdk-typescript v0.3.336](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.336) |

## Files

- `data.csv`: the record, one line per row
- `data.json`: the same rows with this metadata
- `CITATION.cff`: how to cite the record
- `weeks/`: one page per week the record lists, every row with its source and its page in the record
- `companies/`: one page per company the record lists, the same way
- `models/`: one page per model the record lists, the same way

Both data files are copied daily from https://deployedbyai.com/log/data.csv and https://deployedbyai.com/log/data.json, unchanged.

## Data dictionary

Each field, in the order of `data.csv`'s header, with the number of rows where it is not empty.

| Field | Rows with a value | What it holds |
|---|---:|---|
| `row_key` | 3,896 | The row's key: 12 lowercase hexadecimal characters, drawn at random when the row enters the record and kept for the life of the row. |
| `company` | 3,896 | The name of the company the row is filed under, as its company page names it. |
| `subject` | 3,896 | What the row is about, in a few words: the heading of the row's own page. |
| `what_shipped` | 3,896 | The row's one sentence on what shipped, as its own page prints it. |
| `lane` | 3,753 | The lane the row is filed in: Models and APIs; Tools and products; Robotics, hardware and chips; Breakthroughs; Funding and acquisitions. Null for an edition's lead, which is filed in no lane. |
| `edition_n` | 615 | The number of the edition that carried the row. Null for a row no edition has carried. |
| `edition_date` | 615 | The date of the edition that carried the row, as YYYY-MM-DD. Null for a row no edition has carried. |
| `published_date` | 3,321 | The date the publisher's own page gives, as YYYY-MM-DD, kept when an edition later carries the row. Null where the row has none, as on a row that entered the record with an edition, which is dated by its edition. |
| `date_label` | 3,896 | The row's date in words: Published and the publisher's date on a row no edition has carried; otherwise Edition, the edition's number, a comma and the edition's date. A row whose publisher's date has not yet come in New York carries, in place of that date, the words its own page prints for it until that day. |
| `source` | 3,896 | The source the row cites, in words: the publisher and its page, as the row's source line prints it. |
| `source_url` | 3,896 | The URL of the publisher's own page the row is sourced to. |
| `record_url` | 3,896 | The row's own page on The Deploy Log, with ?k=data, the key that marks a visit as coming from this file. |
| `added_at` | 3,896 | When the row entered the record, an ISO 8601 timestamp in UTC. It is not the day the thing shipped. |
| `models` | 341 | The ids of the AI models the row's subject names, read by the matcher the model pages use, in the order the subject names them: each is the 12 lowercase hexadecimal characters of the model's page, the page at /log/model/ followed by that id. A model has a page only when rows from 2 or more companies name it; one below that still carries its id here, and the week and month pages count it among the models seen for the first time. Empty when the subject names none. In the CSV, the ids joined by semicolons. |
| `platforms` | 615 | The ids of the platforms the row's subject or what_shipped names (the subject alone for MCP servers), or whose own source is a model's page on the platform whose file list held weight files when last read (read when the row is admitted and again every day), read by the matcher the platform pages use, in the order of the record's list of platforms: each is the 12 lowercase hexadecimal characters of the platform's page, the page at /log/platform/ followed by that id. A platform has a page only when 10 or more rows from 2 or more companies name it, 10 or more of them from companies other than its owners, except Google AI Studio, Microsoft Foundry and Google Antigravity, where their owners' rows count too; one below that still carries its id here. A row that names a platform did not necessarily ship on it. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `updated` | 3,896 | When the row was last written, an ISO 8601 timestamp in UTC: the instant it entered the record, or the instant it was last written again, as when an edition that carries it enters the record. Null where the record holds only a day for it. Each page that lists rows gives, as the day it last changed, New York's day of the newest of these among its rows; a row's own page gives that day or the day the row is dated, whichever is later. It is not the day the thing shipped. |
| `kind` | 3,896 | How the row entered the record: backfill, a release read from the publisher's own page and dated by the publisher's date; edition_lead or edition_row, an item a Saturday edition carried, dated by the edition, including a publisher's row an edition later carried, which keeps its published_date. |

## Cite this

`CITATION.cff` in this repository gives the record's title, author, license and URL.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution: The Deploy Log, deployedbyai, https://deployedbyai.com/log/, licensed CC BY 4.0
