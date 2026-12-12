# The Deploy Log

Every deployment deployedbyai has carried. Every item sourced to the publisher's own page.

## [What shipped in AI, week of December 7, 2026](https://deployedbyai.com/log/week/2026-W50/)

337 rows are listed for December 7 to 13, 2026 in The Deploy Log, from 74 companies. Anthropic and LangChain shipped the most, 35 rows each, then OpenAI with 28. 335 carry a publisher's date and 2 are placed by their edition. The week runs to Sunday, December 13, 2026, and was still in progress when this file was built on December 12, 2026 (ET).

Every row of this week, with its source: [weeks/2026-W50.md](weeks/2026-W50.md). The record [week by week](weeks/README.md), [company by company](companies/README.md) and [model by model](models/README.md).

## Load it

deployedbyai.com refuses a request that carries Python's default User-Agent, which `pandas.read_csv` sends by default, so the Python example reads this repository's copy, refreshed daily.

```sh
curl -sO https://deployedbyai.com/log/data.csv
```

```python
import pandas as pd

rows = pd.read_csv("https://raw.githubusercontent.com/dotcomjack/the-deploy-log/main/data.csv")
```

The newest dated release, [2026-12-12](https://github.com/dotcomjack/the-deploy-log/releases/tag/2026-12-12), carries `data.csv` and `data.json` as files; every release is at https://github.com/dotcomjack/the-deploy-log/releases

## API

Two GET endpoints return the whole record, every row in one response. A row's fields are described in the [Data dictionary](#data-dictionary). The record also answers over the Model Context Protocol: see [Ask it from an agent](#ask-it-from-an-agent).

| Method | URL | Content-Type | Returns |
|---|---|---|---|
| GET | https://deployedbyai.com/log/data.json | `application/json; charset=utf-8` | One JSON object, with the keys below |
| GET | https://deployedbyai.com/log/data.csv | `text/csv; charset=utf-8` | The 4,334 rows as CSV, under a header line of the field names |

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
| `count` | number | 4,334, the number of objects in `rows` |
| `rows` | array | 4,334 objects, one per row, each keyed by the names in `fields`, in that order |

Example: the first object in `rows`, as `data.json` served it when this file was built on December 12, 2026 (ET). A string longer than 160 characters is cut here and ends in `...`:

```json
{
  "row_key": "e56da1962a0a",
  "company": "Google Workspace",
  "subject": "Google Pics",
  "what_shipped": "Google Pics upgrades to Nano Banana 3 with layer editing, one-click background removal and an inspiration gallery, rolling out to Rapid Release domains in 1 to...",
  "lane": "Tools and products",
  "edition_n": 64,
  "edition_date": "2026-12-12",
  "published_date": null,
  "date_label": "Edition 64, Saturday 12 Dec 2026",
  "source": "Google Workspace, Google Pics upgrades to Nano Banana 3 with layer editing, one-click image tools, and visual inspiration",
  "source_url": "https://workspaceupdates.googleblog.com/2026/12/google-pics-upgrades-to-nano-banana-3-with-layer-editing-one-click-image-tools-and-visual-inspiration.html",
  "record_url": "https://deployedbyai.com/log/e56da1962a0a/google-pics/?k=data",
  "added_at": "2026-12-12T12:01:01.994Z",
  "models": [],
  "platforms": [],
  "updated": "2026-12-12T12:01:01.994Z",
  "kind": "edition_row"
}
```

## Ask it from an agent

The record answers over the Model Context Protocol at `https://deployedbyai.com/log/mcp`: over Streamable HTTP (POST), with no key. Its tools, as the server lists them ([the server's page](https://deployedbyai.com/log/mcp/?k=mcp) also names the protocol versions it speaks):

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

The response, as the server answered it when this file was built on December 12, 2026 (ET), cut to its first row: left out are 2 more objects in `structuredContent.items` and 2 more lines of `content[0].text`:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "content": [
      {
        "type": "text",
        "text": "3 row(s) matching the words given.\nLangChain: langchain-anthropic 1.9.1. langchain-anthropic 1.9.1 requires a finish signal by default on Anthropic's own API and bumps SDK minimums. Published Friday 11 Dec 2026. Source: https://github.com/langchain-ai/langchain/releases/tag/langchain-anthropic%3D%3D1.9.1 Record: https://deployedbyai.com/log/07047ddf9522/langchain-anthropic-1-9-1/?k=mcp"
      }
    ],
    "structuredContent": {
      "items": [
        {
          "id": "07047ddf9522",
          "company": "LangChain",
          "subject": "langchain-anthropic 1.9.1",
          "what_shipped": "langchain-anthropic 1.9.1 requires a finish signal by default on Anthropic's own API and bumps SDK minimums.",
          "shipped": "Published Friday 11 Dec 2026",
          "lane": "Tools and products",
          "source": "LangChain, langchain-anthropic 1.9.1",
          "source_url": "https://github.com/langchain-ai/langchain/releases/tag/langchain-anthropic%3D%3D1.9.1",
          "record_url": "https://deployedbyai.com/log/07047ddf9522/langchain-anthropic-1-9-1/?k=mcp"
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

The record holds 4,334 rows, 4,156 with a publisher's date, 178 placed by their edition, from 177 companies. Rows are listed from September 17, 2025 to December 12, 2026, each by the date of the edition that carried it or, where no edition did, its publisher's date. The newest row entered the record on December 12, 2026 (ET). Every row carries `source_url`, the publisher's own page, and `record_url`, its page in the record at https://deployedbyai.com/log/

## Indexes

- [The Deploy Log](https://deployedbyai.com/log/)
- [Companies](https://deployedbyai.com/log/company/): 119 pages listed in the record's sitemap
- [Models](https://deployedbyai.com/log/model/): 68 pages listed in the record's sitemap
- [Platforms](https://deployedbyai.com/log/platform/): 8 pages listed in the record's sitemap
- [Week by week](https://deployedbyai.com/log/week/): 64 pages listed in the record's sitemap
- [Month by month](https://deployedbyai.com/log/month/): 16 pages listed in the record's sitemap
- [AI tools, version by version](https://deployedbyai.com/log/product/): 176 pages listed in the record's sitemap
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
| [Tools and products](https://deployedbyai.com/log/lane/tools_products/) | 3,420 | 3,397 | 23 |
| [Models and APIs](https://deployedbyai.com/log/lane/models_apis/) | 612 | 550 | 62 |
| [Robotics, hardware and chips](https://deployedbyai.com/log/lane/robotics_hardware_chips/) | 63 | 61 | 2 |
| [Breakthroughs](https://deployedbyai.com/log/lane/breakthroughs/) | 50 | 30 | 20 |
| [Funding and acquisitions](https://deployedbyai.com/log/lane/funding_acquisitions/) | 42 | 42 | 0 |
| Leads (filed in no lane) | 147 | 76 | 71 |
| Total | 4,334 | 4,156 | 178 |

## The 15 companies with the most rows

Ordered by rows, then by name. First and latest are the earliest and newest publisher's date among the company's rows; a row placed by its edition carries no publisher's date in the record and is not in them.

| Company | Rows | With a publisher's date | First | Latest |
|---|---:|---:|---|---|
| [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | 434 | 330 | 2025-09-25 | 2026-12-11 |
| [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | 382 | 382 | 2026-09-16 | 2026-12-11 |
| [Vercel](https://deployedbyai.com/log/company/0e58b1e76c99/vercel/) | 372 | 371 | 2025-09-15 | 2026-12-11 |
| [Anthropic](https://deployedbyai.com/log/company/38efbad8cd2a/anthropic/) | 339 | 338 | 2025-09-15 | 2026-12-11 |
| [LangChain](https://deployedbyai.com/log/company/2de245dc5d3a/langchain/) | 192 | 192 | 2026-09-18 | 2026-12-12 |
| [GitHub](https://deployedbyai.com/log/company/057e2e5f0d0b/github/) | 152 | 152 | 2026-09-17 | 2026-12-11 |
| [Hugging Face](https://deployedbyai.com/log/company/45f89a539985/hugging-face/) | 122 | 122 | 2025-09-16 | 2026-12-11 |
| [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | 121 | 120 | 2026-09-23 | 2026-12-11 |
| [Databricks](https://deployedbyai.com/log/company/9def70023d9f/databricks/) | 120 | 120 | 2026-09-22 | 2026-12-11 |
| [Google Cloud](https://deployedbyai.com/log/company/0cea73712411/google-cloud/) | 114 | 114 | 2026-09-17 | 2026-12-10 |
| [Cloudflare](https://deployedbyai.com/log/company/a248aed96312/cloudflare/) | 104 | 104 | 2026-08-13 | 2026-12-11 |
| [NVIDIA](https://deployedbyai.com/log/company/c0c1c2efa10a/nvidia/) | 74 | 74 | 2026-08-20 | 2026-12-11 |
| [LiteLLM](https://deployedbyai.com/log/company/e6e88af05f6d/litellm/) | 71 | 71 | 2026-09-22 | 2026-12-11 |
| [Qwen](https://deployedbyai.com/log/company/abb905e81511/qwen/) | 69 | 69 | 2026-09-29 | 2026-12-12 |
| [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | 68 | 50 | 2026-08-28 | 2026-12-09 |

## Rows per week, the 8 newest ISO weeks

A row counts in the Monday to Sunday week of its listed date: the date of the edition that carried it, or its publisher's date where no edition did, as the record's own week pages count it. The newest week is the one holding the newest listed date.

| Week | Monday to Sunday | Rows | With a publisher's date | Placed by their edition |
|---|---|---:|---:|---:|
| [2026-W50](https://deployedbyai.com/log/week/2026-W50/) (in progress) | 2026-12-07 to 2026-12-13 | 337 | 335 | 2 |
| [2026-W49](https://deployedbyai.com/log/week/2026-W49/) | 2026-11-30 to 2026-12-06 | 359 | 355 | 4 |
| [2026-W48](https://deployedbyai.com/log/week/2026-W48/) | 2026-11-23 to 2026-11-29 | 272 | 269 | 3 |
| [2026-W47](https://deployedbyai.com/log/week/2026-W47/) | 2026-11-16 to 2026-11-22 | 486 | 485 | 1 |
| [2026-W46](https://deployedbyai.com/log/week/2026-W46/) | 2026-11-09 to 2026-11-15 | 361 | 361 | 0 |
| [2026-W45](https://deployedbyai.com/log/week/2026-W45/) | 2026-11-02 to 2026-11-08 | 267 | 267 | 0 |
| [2026-W44](https://deployedbyai.com/log/week/2026-W44/) | 2026-10-26 to 2026-11-01 | 246 | 246 | 0 |
| [2026-W43](https://deployedbyai.com/log/week/2026-W43/) | 2026-10-19 to 2026-10-25 | 319 | 318 | 1 |

## Rows per month

A row counts in the month of its listed date, as above.

| Month | Rows | With a publisher's date | Placed by their edition |
|---|---:|---:|---:|
| [December 2026](https://deployedbyai.com/log/month/2026-12/) | 644 | 638 | 6 |
| [November 2026](https://deployedbyai.com/log/month/2026-11/) | 1,444 | 1,440 | 4 |
| [October 2026](https://deployedbyai.com/log/month/2026-10/) | 1,262 | 1,248 | 14 |
| [September 2026](https://deployedbyai.com/log/month/2026-09/) | 373 | 356 | 17 |
| [August 2026](https://deployedbyai.com/log/month/2026-08/) | 60 | 50 | 10 |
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
| Total | 4,334 | 4,156 | 178 |

## The 10 rows added most recently

Added is the day the row entered the record, on Eastern Time, not the day the thing shipped.

| Added (ET) | Company | Row | Source |
|---|---|---|---|
| 2026-12-12 | [Ultralytics](https://deployedbyai.com/log/company/cc7ab7c8cefb/ultralytics/) | [Ultralytics 8.4.235](https://deployedbyai.com/log/150ee9b57332/ultralytics-8-4-235/?k=data) | [Ultralytics, Ultralytics 8.4.235](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.235) |
| 2026-12-12 | [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | [SageMaker AI catalog](https://deployedbyai.com/log/f2d26eba3417/sagemaker-ai-catalog/?k=data) | [Amazon Web Services, Amazon SageMaker AI now announces integration with AWS Glue Data Catalog and AWS Context](https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-ai-now-announces-integration-with-aws-glue-data-catalog-and-aws-context/) |
| 2026-12-12 | [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | [Google Pics](https://deployedbyai.com/log/e56da1962a0a/google-pics/?k=data) | [Google Workspace, Google Pics upgrades to Nano Banana 3 with layer editing, one-click image tools, and visual inspiration](https://workspaceupdates.googleblog.com/2026/12/google-pics-upgrades-to-nano-banana-3-with-layer-editing-one-click-image-tools-and-visual-inspiration.html) |
| 2026-12-12 | [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | [Gemini Transcribe Live 1](https://deployedbyai.com/log/cbbb78d018d0/gemini-transcribe-live-1/?k=data) | [Google, Accurate, robust transcription for real-world audio](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) |
| 2026-12-12 | [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | [Gemini plugins](https://deployedbyai.com/log/c3532fd40096/gemini-plugins/?k=data) | [Google Workspace, Get more out of the Gemini app with new plugins](https://workspaceupdates.googleblog.com/2026/12/get-more-out-of-gemini-app-with-new-plugins.html) |
| 2026-12-12 | [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | [Amazon Transcribe API](https://deployedbyai.com/log/c0c8c217edcf/amazon-transcribe-api/?k=data) | [Amazon Web Services, Get transcripts in seconds with the new Amazon Transcribe synchronous API](https://aws.amazon.com/blogs/machine-learning/get-transcripts-in-seconds-with-the-new-amazon-transcribe-synchronous-api/) |
| 2026-12-12 | [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | [Claude Managed Agents](https://deployedbyai.com/log/a1a4df2078c8/claude-managed-agents/?k=data) | [Amazon Web Services, Introducing Claude Managed Agents for Amazon Bedrock (preview)](https://aws.amazon.com/blogs/machine-learning/introducing-claude-managed-agents-for-amazon-bedrock-preview/) |
| 2026-12-12 | [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | [AgentCore payment tools](https://deployedbyai.com/log/9a911e720226/agentcore-payment-tools/?k=data) | [Amazon Web Services, Enable safe agentic payments through your agent with AgentCore payments](https://aws.amazon.com/blogs/machine-learning/enable-safe-agentic-payments-through-your-agent-with-agentcore-payments/) |
| 2026-12-12 | [Google DeepMind](https://deployedbyai.com/log/company/c98c3052b742/google-deepmind/) | [Nano Banana 3](https://deployedbyai.com/log/880214d18a64/nano-banana-3/?k=data) | [Google DeepMind, Nano Banana 3 brings precise creative control to your images](https://deepmind.google/blog/nano-banana-3-brings-precise-creative-control-to-your-images/) |
| 2026-12-12 | [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | [Gemini connected apps](https://deployedbyai.com/log/7bd53da20556/gemini-connected-apps/?k=data) | [Google, Hand off more to-dos with new connected apps in Gemini.](https://blog.google/innovation-and-ai/products/gemini-app/connected-apps/) |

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
| `row_key` | 4,334 | The row's key: 12 lowercase hexadecimal characters, drawn at random when the row enters the record and kept for the life of the row. |
| `company` | 4,334 | The name of the company the row is filed under, as its company page names it. |
| `subject` | 4,334 | What the row is about, in a few words: the heading of the row's own page. |
| `what_shipped` | 4,334 | The row's one sentence on what shipped, as its own page prints it. |
| `lane` | 4,187 | The lane the row is filed in: Models and APIs; Tools and products; Robotics, hardware and chips; Breakthroughs; Funding and acquisitions. Null for an edition's lead, which is filed in no lane. |
| `edition_n` | 651 | The number of the edition that carried the row. Null for a row no edition has carried. |
| `edition_date` | 651 | The date of the edition that carried the row, as YYYY-MM-DD. Null for a row no edition has carried. |
| `published_date` | 4,156 | The date the publisher's own page gives, as YYYY-MM-DD, kept when an edition later carries the row. Null where the record holds none for the row. A row that entered the record with an edition is dated by its edition either way. |
| `date_label` | 4,334 | The row's date in words: Published and the publisher's date on a row no edition has carried; otherwise Edition, the edition's number, a comma and the edition's date. A row whose publisher's date has not yet come in New York carries, in place of that date, the words its own page prints for it until that day. |
| `source` | 4,334 | The source the row cites, in words: the publisher and its page, as the row's source line prints it. |
| `source_url` | 4,334 | The URL of the publisher's own page the row is sourced to. |
| `record_url` | 4,334 | The row's own page on The Deploy Log, with ?k=data, the key that marks a visit as coming from this file. |
| `added_at` | 4,334 | When the row entered the record, an ISO 8601 timestamp in UTC. It is not the day the thing shipped. |
| `models` | 373 | The ids of the AI models the row's subject names, read by the matcher the model pages use, in the order the subject names them: each is the 12 lowercase hexadecimal characters of the model's page, the page at /log/model/ followed by that id. A model has a page only when rows from 2 or more companies name it; one below that still carries its id here, and the week and month pages count it among the models seen for the first time. Empty when the subject names none. In the CSV, the ids joined by semicolons. |
| `platforms` | 667 | The ids of the platforms the row's subject or what_shipped names (the subject alone for MCP servers), or whose own source is a model's page on the platform whose file list held weight files when last read (read when the row is admitted and again every day), read by the matcher the platform pages use, in the order of the record's list of platforms: each is the 12 lowercase hexadecimal characters of the platform's page, the page at /log/platform/ followed by that id. A platform has a page only when 10 or more rows from 2 or more companies name it, 10 or more of them from companies other than its owners, except Google AI Studio, Microsoft Foundry and Google Antigravity, where their owners' rows count too; one below that still carries its id here. A row that names a platform did not necessarily ship on it. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `updated` | 4,334 | When the row was last written, an ISO 8601 timestamp in UTC: the instant it entered the record, or the instant it was last written again, as when an edition that carries it enters the record. Null where the record holds only a day for it. Each page that lists rows gives, as the day it last changed, New York's day of the newest of these among its rows; a row's own page gives that day or the day the row is dated, whichever is later. It is not the day the thing shipped. |
| `kind` | 4,334 | How the row entered the record: backfill, a release read from the publisher's own page and dated by the publisher's date; edition_lead or edition_row, an item a Saturday edition carried, dated by the edition, including a publisher's row an edition later carried, which keeps its published_date. |

## Cite this

`CITATION.cff` in this repository gives the record's title, author, license and URL.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution: The Deploy Log, deployedbyai, https://deployedbyai.com/log/, licensed CC BY 4.0
