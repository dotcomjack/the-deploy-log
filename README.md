# The Deploy Log

Every deployment deployedbyai has carried. Every item sourced to the publisher's own page.

## [What shipped in AI, week of November 30, 2026](https://deployedbyai.com/log/week/2026-W49/)

338 rows are listed for November 30 to December 6, 2026 in The Deploy Log, from 86 companies. OpenAI shipped the most, 43 rows, then Anthropic with 31. 328 carry a publisher's date and 10 are placed by their edition. The week runs to Sunday, December 6, 2026, and was still in progress when this file was built on December 5, 2026 (ET).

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

The newest dated release, [2026-12-05](https://github.com/dotcomjack/the-deploy-log/releases/tag/2026-12-05), carries `data.csv` and `data.json` as files; every release is at https://github.com/dotcomjack/the-deploy-log/releases

## API

Two GET endpoints return the whole record, every row in one response. A row's fields are described in the [Data dictionary](#data-dictionary). The record also answers over the Model Context Protocol: see [Ask it from an agent](#ask-it-from-an-agent).

| Method | URL | Content-Type | Returns |
|---|---|---|---|
| GET | https://deployedbyai.com/log/data.json | `application/json; charset=utf-8` | One JSON object, with the keys below |
| GET | https://deployedbyai.com/log/data.csv | `text/csv; charset=utf-8` | The 3,976 rows as CSV, under a header line of the field names |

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
| `count` | number | 3,976, the number of objects in `rows` |
| `rows` | array | 3,976 objects, one per row, each keyed by the names in `fields`, in that order |

Example: the first object in `rows`, as `data.json` served it when this file was built on December 5, 2026 (ET). A string longer than 160 characters is cut here and ends in `...`:

```json
{
  "row_key": "2eafaf51c212",
  "company": "Google",
  "subject": "Gemini 4 Live",
  "what_shipped": "Gemini 4 Live cuts time to first audio by over 3x versus Gemini 3.8 Live, down to 0.39 seconds, and reaches 79.6% on Tau Voice v2, up from 65.1%. It adds...",
  "lane": null,
  "edition_n": 63,
  "edition_date": "2026-12-05",
  "published_date": null,
  "date_label": "Edition 63, Saturday 5 Dec 2026",
  "source": "Google, Introducing Gemini 4 Live and Gemini 4 Live Translate",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/",
  "record_url": "https://deployedbyai.com/log/2eafaf51c212/gemini-4-live/?k=data",
  "added_at": "2026-12-05T12:01:03.114Z",
  "models": [
    "b1999fb3cb48"
  ],
  "platforms": [],
  "updated": "2026-12-05T12:01:03.114Z",
  "kind": "edition_lead"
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

The response, as the server answered it when this file was built on December 5, 2026 (ET), cut to its first row: left out are 2 more objects in `structuredContent.items` and 2 more lines of `content[0].text`:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "content": [
      {
        "type": "text",
        "text": "3 row(s) matching the words given.\nOpenAI: ChatGPT dots. Dots reach ChatGPT Plus worldwide and expand to the EEA, the UK and Switzerland. They are on by default in ChatGPT Enterprise and available across all Business seat types, with 10,000+ plugins in the ChatGPT Plugin directory. Edition 63, Saturday 5 Dec 2026. Source: https://openai.com/index/bringing-dots-to-more-people-in-chatgpt Record: https://deployedbyai.com/log/7fb77b7127c6/chatgpt-dots/?k=mcp"
      }
    ],
    "structuredContent": {
      "items": [
        {
          "id": "7fb77b7127c6",
          "company": "OpenAI",
          "subject": "ChatGPT dots",
          "what_shipped": "Dots reach ChatGPT Plus worldwide and expand to the EEA, the UK and Switzerland. They are on by default in ChatGPT Enterprise and available across all Business seat types, with 10,000+ plugins in the ChatGPT Plugin directory.",
          "shipped": "Edition 63, Saturday 5 Dec 2026",
          "lane": null,
          "source": "OpenAI, Bringing dots to more people in ChatGPT",
          "source_url": "https://openai.com/index/bringing-dots-to-more-people-in-chatgpt",
          "record_url": "https://deployedbyai.com/log/7fb77b7127c6/chatgpt-dots/?k=mcp"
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

The record holds 3,976 rows, 3,391 with a publisher's date, 585 placed by their edition, from 171 companies. Rows are listed from September 17, 2025 to December 5, 2026, each by the date of the edition that carried it or, where no edition did, its publisher's date. The newest row entered the record on December 5, 2026 (ET). Every row carries `source_url`, the publisher's own page, and `record_url`, its page in the record at https://deployedbyai.com/log/

## Indexes

- [The Deploy Log](https://deployedbyai.com/log/)
- [Companies](https://deployedbyai.com/log/company/): 117 pages listed in the record's sitemap
- [Models](https://deployedbyai.com/log/model/): 65 pages listed in the record's sitemap
- [Platforms](https://deployedbyai.com/log/platform/): 8 pages listed in the record's sitemap
- [Week by week](https://deployedbyai.com/log/week/): 63 pages listed in the record's sitemap
- [Month by month](https://deployedbyai.com/log/month/): 16 pages listed in the record's sitemap
- [AI tools, version by version](https://deployedbyai.com/log/product/): 166 pages listed in the record's sitemap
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
| [Tools and products](https://deployedbyai.com/log/lane/tools_products/) | 3,112 | 2,855 | 257 |
| [Models and APIs](https://deployedbyai.com/log/lane/models_apis/) | 567 | 418 | 149 |
| [Robotics, hardware and chips](https://deployedbyai.com/log/lane/robotics_hardware_chips/) | 62 | 45 | 17 |
| [Breakthroughs](https://deployedbyai.com/log/lane/breakthroughs/) | 50 | 27 | 23 |
| [Funding and acquisitions](https://deployedbyai.com/log/lane/funding_acquisitions/) | 39 | 39 | 0 |
| Leads (filed in no lane) | 146 | 7 | 139 |
| Total | 3,976 | 3,391 | 585 |

## The 15 companies with the most rows

Ordered by rows, then by name. First and latest are the earliest and newest publisher's date among the company's rows; a row placed by its edition carries no publisher's date in the record and is not in them.

| Company | Rows | With a publisher's date | First | Latest |
|---|---:|---:|---|---|
| [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | 405 | 294 | 2025-09-25 | 2026-12-05 |
| [Vercel](https://deployedbyai.com/log/company/0e58b1e76c99/vercel/) | 363 | 162 | 2025-09-18 | 2026-12-04 |
| [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | 357 | 348 | 2026-09-16 | 2026-12-04 |
| [Anthropic](https://deployedbyai.com/log/company/38efbad8cd2a/anthropic/) | 304 | 259 | 2025-10-16 | 2026-12-04 |
| [LangChain](https://deployedbyai.com/log/company/2de245dc5d3a/langchain/) | 153 | 152 | 2026-09-20 | 2026-12-04 |
| [GitHub](https://deployedbyai.com/log/company/057e2e5f0d0b/github/) | 143 | 130 | 2026-09-17 | 2026-12-04 |
| [Hugging Face](https://deployedbyai.com/log/company/45f89a539985/hugging-face/) | 118 | 68 | 2025-09-17 | 2026-12-04 |
| [Databricks](https://deployedbyai.com/log/company/9def70023d9f/databricks/) | 110 | 110 | 2026-09-22 | 2026-12-03 |
| [Google Cloud](https://deployedbyai.com/log/company/0cea73712411/google-cloud/) | 105 | 105 | 2026-09-17 | 2026-12-04 |
| [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | 101 | 89 | 2026-09-23 | 2026-12-04 |
| [Cloudflare](https://deployedbyai.com/log/company/a248aed96312/cloudflare/) | 90 | 81 | 2026-08-13 | 2026-12-04 |
| [NVIDIA](https://deployedbyai.com/log/company/c0c1c2efa10a/nvidia/) | 70 | 63 | 2026-08-20 | 2026-12-04 |
| [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | 64 | 48 | 2026-08-28 | 2026-12-03 |
| [LiteLLM](https://deployedbyai.com/log/company/e6e88af05f6d/litellm/) | 59 | 59 | 2026-09-22 | 2026-12-04 |
| [Qwen](https://deployedbyai.com/log/company/abb905e81511/qwen/) | 59 | 59 | 2026-09-29 | 2026-12-04 |

## Rows per week, the 8 newest ISO weeks

A row counts in the Monday to Sunday week of its listed date: the date of the edition that carried it, or its publisher's date where no edition did, as the record's own week pages count it. The newest week is the one holding the newest listed date.

| Week | Monday to Sunday | Rows | With a publisher's date | Placed by their edition |
|---|---|---:|---:|---:|
| [2026-W49](https://deployedbyai.com/log/week/2026-W49/) (in progress) | 2026-11-30 to 2026-12-06 | 338 | 328 | 10 |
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
| [December 2026](https://deployedbyai.com/log/month/2026-12/) | 286 | 276 | 10 |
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
| Total | 3,976 | 3,391 | 585 |

## The 10 rows added most recently

Added is the day the row entered the record, on Eastern Time, not the day the thing shipped.

| Added (ET) | Company | Row | Source |
|---|---|---|---|
| 2026-12-05 | [Ollama](https://deployedbyai.com/log/company/f5b7c084312d/ollama/) | [Ollama v0.40.21](https://deployedbyai.com/log/e9cf30ef7440/ollama-v0-40-21/?k=data) | [Ollama, v0.40.21](https://github.com/ollama/ollama/releases/tag/v0.40.21) |
| 2026-12-05 | [Notion](https://deployedbyai.com/log/company/4751f64514b9/notion/) | [Notion Notetaker](https://deployedbyai.com/log/acc89c4d9ffa/notion-notetaker/?k=data) | [Notion, Introducing: Notion Notetaker](https://www.notion.com/releases/2026-12-01) |
| 2026-12-05 | [Mistral](https://deployedbyai.com/log/company/72d07fed89b4/mistral/) | [Voxtral Transcribe 3](https://deployedbyai.com/log/ab05a3327d00/voxtral-transcribe-3/?k=data) | [Mistral, Voxtral Transcribe 3: Under the hood.](https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/) |
| 2026-12-05 | [Allen Institute for AI](https://deployedbyai.com/log/company/0094e3ea82f8/allen-institute-for-ai/) | [Molmo 3](https://deployedbyai.com/log/a6131a2314e2/molmo-3/?k=data) | [Allen Institute for AI, Molmo 3: Bringing 3D understanding and grounding to an open vision-language model](https://allenai.org/blog/molmo3) |
| 2026-12-05 | [Mistral](https://deployedbyai.com/log/company/72d07fed89b4/mistral/) | [Mistral Multimodal Embed](https://deployedbyai.com/log/94883c948c25/mistral-multimodal-embed/?k=data) | [Mistral, Introducing Mistral Multimodal Embed](https://mistral.ai/news/mistral-multimodal-embed/) |
| 2026-12-05 | [Google Workspace](https://deployedbyai.com/log/company/d690a81815c8/google-workspace/) | [Meet speech translation](https://deployedbyai.com/log/8b6adc67ff2a/meet-speech-translation/?k=data) | [Google Workspace, Faster, more accurate real-time speech translation in Google Meet with Gemini 4 Live Translate](https://workspaceupdates.googleblog.com/2026/12/faster-more-accurate-real-time-speech-translation-in-Google-Meet-with-Gemini-4-Live-Translate.html) |
| 2026-12-05 | [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | [ChatGPT dots](https://deployedbyai.com/log/7fb77b7127c6/chatgpt-dots/?k=data) | [OpenAI, Bringing dots to more people in ChatGPT](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt) |
| 2026-12-05 | [NVIDIA](https://deployedbyai.com/log/company/c0c1c2efa10a/nvidia/) | [DGX Spark clusters](https://deployedbyai.com/log/46dd368c42ad/dgx-spark-clusters/?k=data) | [NVIDIA, NVIDIA Local AI Systems Give America Private, Secure Access to Open Source Models, Agents and Operating Systems Running on Device](https://blogs.nvidia.com/blog/local-ai-openshell-rtx-spark-gtc-dc/) |
| 2026-12-05 | [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | [Gemini 4 Live](https://deployedbyai.com/log/2eafaf51c212/gemini-4-live/?k=data) | [Google, Introducing Gemini 4 Live and Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) |
| 2026-12-05 | [Waymo](https://deployedbyai.com/log/company/70caf3ad4265/waymo/) | [Waymo AMD compute](https://deployedbyai.com/log/2a81cc03705a/waymo-amd-compute/?k=data) | [Waymo, Waymo Selects AMD to Help Power Autonomous Driving Compute at Scale](https://waymo.com/blog/2026/12/waymoxamd/) |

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
| `row_key` | 3,976 | The row's key: 12 lowercase hexadecimal characters, drawn at random when the row enters the record and kept for the life of the row. |
| `company` | 3,976 | The name of the company the row is filed under, as its company page names it. |
| `subject` | 3,976 | What the row is about, in a few words: the heading of the row's own page. |
| `what_shipped` | 3,976 | The row's one sentence on what shipped, as its own page prints it. |
| `lane` | 3,830 | The lane the row is filed in: Models and APIs; Tools and products; Robotics, hardware and chips; Breakthroughs; Funding and acquisitions. Null for an edition's lead, which is filed in no lane. |
| `edition_n` | 631 | The number of the edition that carried the row. Null for a row no edition has carried. |
| `edition_date` | 631 | The date of the edition that carried the row, as YYYY-MM-DD. Null for a row no edition has carried. |
| `published_date` | 3,391 | The date the publisher's own page gives, as YYYY-MM-DD, kept when an edition later carries the row. Null where the row has none, as on a row that entered the record with an edition, which is dated by its edition. |
| `date_label` | 3,976 | The row's date in words: Published and the publisher's date on a row no edition has carried; otherwise Edition, the edition's number, a comma and the edition's date. A row whose publisher's date has not yet come in New York carries, in place of that date, the words its own page prints for it until that day. |
| `source` | 3,976 | The source the row cites, in words: the publisher and its page, as the row's source line prints it. |
| `source_url` | 3,976 | The URL of the publisher's own page the row is sourced to. |
| `record_url` | 3,976 | The row's own page on The Deploy Log, with ?k=data, the key that marks a visit as coming from this file. |
| `added_at` | 3,976 | When the row entered the record, an ISO 8601 timestamp in UTC. It is not the day the thing shipped. |
| `models` | 345 | The ids of the AI models the row's subject names, read by the matcher the model pages use, in the order the subject names them: each is the 12 lowercase hexadecimal characters of the model's page, the page at /log/model/ followed by that id. A model has a page only when rows from 2 or more companies name it; one below that still carries its id here, and the week and month pages count it among the models seen for the first time. Empty when the subject names none. In the CSV, the ids joined by semicolons. |
| `platforms` | 626 | The ids of the platforms the row's subject or what_shipped names (the subject alone for MCP servers), or whose own source is a model's page on the platform whose file list held weight files when last read (read when the row is admitted and again every day), read by the matcher the platform pages use, in the order of the record's list of platforms: each is the 12 lowercase hexadecimal characters of the platform's page, the page at /log/platform/ followed by that id. A platform has a page only when 10 or more rows from 2 or more companies name it, 10 or more of them from companies other than its owners, except Google AI Studio, Microsoft Foundry and Google Antigravity, where their owners' rows count too; one below that still carries its id here. A row that names a platform did not necessarily ship on it. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `updated` | 3,976 | When the row was last written, an ISO 8601 timestamp in UTC: the instant it entered the record, or the instant it was last written again, as when an edition that carries it enters the record. Null where the record holds only a day for it. Each page that lists rows gives, as the day it last changed, New York's day of the newest of these among its rows; a row's own page gives that day or the day the row is dated, whichever is later. It is not the day the thing shipped. |
| `kind` | 3,976 | How the row entered the record: backfill, a release read from the publisher's own page and dated by the publisher's date; edition_lead or edition_row, an item a Saturday edition carried, dated by the edition, including a publisher's row an edition later carried, which keeps its published_date. |

## Cite this

`CITATION.cff` in this repository gives the record's title, author, license and URL.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution: The Deploy Log, deployedbyai, https://deployedbyai.com/log/, licensed CC BY 4.0
