# The Deploy Log

Every deployment deployedbyai has carried. Every item sourced to the publisher's own page.

## [What shipped in AI, week of December 28, 2026](https://deployedbyai.com/log/week/2026-W53/)

51 rows are listed for December 28, 2026 to January 3, 2027 in The Deploy Log, from 28 companies. claude-mem and Qwen shipped the most, 5 rows each, then Ruflo with 4. 51 carry a publisher's date and 0 are placed by their edition. The week runs to Sunday, January 3, 2027, and was still in progress when this file was built on December 30, 2026 (ET).

The week's 8 rows that are not GitHub releases, newest first by the time each entered the record:

- Fireworks AI: [GLM 5.4 on Fireworks Spot](https://deployedbyai.com/log/7af7ba8bad19/glm-5-4-on-fireworks-spot/?k=repo). Spot tier is available on GLM 5.4 at 50% of Standard price: <span>$</span>0.70 input, <span>$</span>0.13 cached input, <span>$</span>2.20 output per 1M tokens. Published December 28, 2026. Source: [docs.fireworks.ai](https://docs.fireworks.ai/updates/changelog#2026-12-28)
- Databricks: [Genie Migrate Assessment](https://deployedbyai.com/log/4486e895deb2/genie-migrate-assessment/?k=repo). Genie Migrate assessment and planning is generally available for SQL Server, Azure Synapse, Teradata, Oracle, Snowflake, Redshift and BigQuery, generating dependency-ordered migration plans. Published December 29, 2026. Source: [databricks.com](https://www.databricks.com/blog/confidently-plan-your-migration-databricks-lakehouse-genie-migrate-assessment-now-generally)
- OpenBMB: [MiniCPM-o 5.5](https://deployedbyai.com/log/a4194f5a89bb/minicpm-o-5-5/?k=repo). MiniCPM-o 5.5, a 35B-A3B MoE full-duplex omni-modal agent model, released with BF16, GGUF, GPTQ and AWQ weights and vLLM, SGLang and llama.cpp support. Published December 28, 2026. Source: [huggingface.co](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- OpenBMB: [MiniCPM-o-5.5 VL-only DSpark](https://deployedbyai.com/log/84d1432df0a8/minicpm-o-5-5-vl-only-dspark/?k=repo). OpenBMB released MiniCPM-o-5.5 VL-only DSpark, a 389,235,457-parameter, 5-layer speculative draft checkpoint for the MiniCPM-o-5.5 target model, 15 draft tokens per forward pass. Published December 29, 2026. Source: [huggingface.co](https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark)
- inclusionAI: [LLaDA3.0-Live](https://deployedbyai.com/log/5aee6f6e3d32/llada3-0-live/?k=repo). An open-source full-duplex speech-to-speech model for Chinese and English, with a 7.9B mixture-of-experts Thinker activating 1.3B parameters per token and a 24 kHz Talker. Published December 28, 2026. Source: [huggingface.co](https://huggingface.co/inclusionAI/LLaDA3.0-Live)
- Amazon Web Services: [AWS Quick in GovCloud (US-West)](https://deployedbyai.com/log/de1720d982ef/aws-quick-in-govcloud-us-west/?k=repo). AWS Quick Flows, research, upgraded chat agents, chat modes, and Microsoft 365 GCC High connectivity are now available in the AWS GovCloud (US-West) Region. Published December 28, 2026. Source: [aws.amazon.com](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-quick-flows-govcloud-west/)
- inclusionAI: [DT-OCR-1.0](https://deployedbyai.com/log/2e1f5ec0ccc9/dt-ocr-1-0/?k=repo). A 0.8B document OCR model fine-tuned from Qwen3.5 for text, tables and LaTeX formulas, scoring 97.83 on OmniDocBench v1.6. Published December 28, 2026. Source: [huggingface.co](https://huggingface.co/inclusionAI/DT-OCR-1.0)
- Netlify: [Agent Runners steering and queue](https://deployedbyai.com/log/a8e39256bd7e/agent-runners-steering-and-queue/?k=repo). Agent Runners now accepts prompts mid-task to steer the current work, and queues up to three follow-ups that start in order even if the tab is closed. Published December 28, 2026. Source: [netlify.com](https://www.netlify.com/changelog/2026-12-28-agent-runners-steer-and-queue-prompts/)

Every row of this week, with its source: [weeks/2026-W53.md](weeks/2026-W53.md). The record [week by week](weeks/README.md), [month by month](months/README.md), [company by company](companies/README.md) and [model by model](models/README.md).

## Load it

deployedbyai.com refuses a request that carries Python's default User-Agent, which `pandas.read_csv` sends by default, so the Python example reads this repository's copy, refreshed daily.

```sh
curl -sO https://deployedbyai.com/log/data.csv
```

```python
import pandas as pd

rows = pd.read_csv("https://raw.githubusercontent.com/dotcomjack/the-deploy-log/main/data.csv")
```

The newest dated release, [2026-12-29](https://github.com/dotcomjack/the-deploy-log/releases/tag/2026-12-29), carries `data.csv` and `data.json` as files; every release is at https://github.com/dotcomjack/the-deploy-log/releases

## API

Two GET endpoints return the whole record, every row in one response. A row's fields are described in the [Data dictionary](#data-dictionary). The record also answers over the Model Context Protocol: see [Ask it from an agent](#ask-it-from-an-agent).

| Method | URL | Content-Type | Returns |
|---|---|---|---|
| GET | https://deployedbyai.com/log/data.json | `application/json; charset=utf-8` | One JSON object, with the keys below |
| GET | https://deployedbyai.com/log/data.csv | `text/csv; charset=utf-8` | The 5,671 rows as CSV, under a header line of the field names |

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
| `count` | number | 5,671, the number of objects in `rows` |
| `rows` | array | 5,671 objects, one per row, each keyed by the names in `fields`, in that order |

Example: the first object in `rows`, as `data.json` served it when this file was built on December 30, 2026 (ET):

```json
{
  "row_key": "5d72cc6e7615",
  "company": "Qwen",
  "subject": "Qwen Code Desktop v0.35.0",
  "what_shipped": "Qwen Code Desktop v0.35.0 adds a tray task center, MCP server reconnection in the daemon and ACP, and reasoning effort for sub-sessions.",
  "lane": "Tools and products",
  "edition_n": null,
  "edition_date": null,
  "published_date": "2026-12-30",
  "date_label": "Published Wednesday 30 Dec 2026",
  "source": "Qwen, Qwen Code Desktop v0.35.0",
  "source_url": "https://github.com/QwenLM/qwen-code/releases/tag/desktop-v0.35.0",
  "record_url": "https://deployedbyai.com/log/5d72cc6e7615/qwen-code-desktop-v0-35-0/?k=data",
  "added_at": "2026-12-30T06:14:22.408Z",
  "models": [],
  "platforms": [],
  "updated": "2026-12-30T06:14:22.408Z",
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
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "search_deployments", "arguments": {"query": "claude-mem", "limit": 3}}}'
```

The response, as the server answered it when this file was built on December 30, 2026 (ET), cut to its first row: left out are 2 more objects in `structuredContent.items` and 2 more lines of `content[0].text`:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "content": [
      {
        "type": "text",
        "text": "3 row(s) matching the words given.\nclaude-mem v18.2.0. claude-mem v18.2.0 fixes update interruptions on Macs, Windows hook timing, and note scoping across projects and branches. Published Tuesday 29 Dec 2026. Source: https://github.com/thedotmack/claude-mem/releases/tag/v18.2.0 Record: https://deployedbyai.com/log/893dc23d5f63/claude-mem-v18-2-0/?k=mcp"
      }
    ],
    "structuredContent": {
      "items": [
        {
          "id": "893dc23d5f63",
          "company": "claude-mem",
          "subject": "claude-mem v18.2.0",
          "what_shipped": "claude-mem v18.2.0 fixes update interruptions on Macs, Windows hook timing, and note scoping across projects and branches.",
          "shipped": "Published Tuesday 29 Dec 2026",
          "lane": "Tools and products",
          "source": "claude-mem, claude-mem v18.2.0",
          "source_url": "https://github.com/thedotmack/claude-mem/releases/tag/v18.2.0",
          "record_url": "https://deployedbyai.com/log/893dc23d5f63/claude-mem-v18-2-0/?k=mcp"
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

The record holds 5,671 rows, 5,665 with a publisher's date, 6 placed by their edition, from 218 companies. Rows are listed from December 7, 2022 to December 30, 2026, each by the date of the edition that carried it or, where no edition did, its publisher's date. The newest row entered the record on December 30, 2026 (ET). Every row carries `source_url`, the publisher's own page, and `record_url`, its page in the record at https://deployedbyai.com/log/

## Indexes

- [The Deploy Log](https://deployedbyai.com/log/)
- [Companies](https://deployedbyai.com/log/company/): 149 pages listed in the record's sitemap
- [Models](https://deployedbyai.com/log/model/): 88 pages listed in the record's sitemap
- [Platforms](https://deployedbyai.com/log/platform/): 10 pages listed in the record's sitemap
- [Week by week](https://deployedbyai.com/log/week/): 67 pages listed in the record's sitemap
- [Month by month](https://deployedbyai.com/log/month/): 16 pages listed in the record's sitemap
- [AI tools, version by version](https://deployedbyai.com/log/product/): 215 pages listed in the record's sitemap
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
| [Tools and products](https://deployedbyai.com/log/lane/tools_products/) | 4,622 | 4,621 | 1 |
| [Models and APIs](https://deployedbyai.com/log/lane/models_apis/) | 743 | 739 | 4 |
| [Robotics, hardware and chips](https://deployedbyai.com/log/lane/robotics_hardware_chips/) | 61 | 61 | 0 |
| [Breakthroughs](https://deployedbyai.com/log/lane/breakthroughs/) | 50 | 50 | 0 |
| [Funding and acquisitions](https://deployedbyai.com/log/lane/funding_acquisitions/) | 45 | 45 | 0 |
| Leads (filed in no lane) | 150 | 149 | 1 |
| Total | 5,671 | 5,665 | 6 |

## The 15 companies with the most rows

Ordered by rows, then by name. First and latest are the earliest and newest publisher's date among the company's rows; a row placed by its edition carries no publisher's date in the record and is not in them.

| Company | Rows | With a publisher's date | First | Latest |
|---|---:|---:|---|---|
| [OpenAI](https://deployedbyai.com/log/company/8e31fcb84155/openai/) | 539 | 539 | 2025-09-15 | 2026-12-28 |
| [Anthropic](https://deployedbyai.com/log/company/38efbad8cd2a/anthropic/) | 479 | 478 | 2025-09-15 | 2026-12-23 |
| [Amazon Web Services](https://deployedbyai.com/log/company/7bfc964582ce/amazon-web-services/) | 442 | 442 | 2026-09-16 | 2026-12-28 |
| [Vercel](https://deployedbyai.com/log/company/0e58b1e76c99/vercel/) | 407 | 407 | 2025-09-15 | 2026-12-26 |
| [LangChain](https://deployedbyai.com/log/company/2de245dc5d3a/langchain/) | 236 | 236 | 2025-04-22 | 2026-12-29 |
| [GitHub](https://deployedbyai.com/log/company/057e2e5f0d0b/github/) | 178 | 178 | 2026-09-17 | 2026-12-22 |
| [Google](https://deployedbyai.com/log/company/4b181d6cc893/google/) | 159 | 159 | 2026-09-02 | 2026-12-18 |
| [Databricks](https://deployedbyai.com/log/company/9def70023d9f/databricks/) | 149 | 149 | 2026-09-22 | 2026-12-29 |
| [Cloudflare](https://deployedbyai.com/log/company/a248aed96312/cloudflare/) | 137 | 137 | 2026-08-13 | 2026-12-22 |
| [Hugging Face](https://deployedbyai.com/log/company/45f89a539985/hugging-face/) | 132 | 132 | 2025-09-16 | 2026-12-29 |
| [Google Cloud](https://deployedbyai.com/log/company/0cea73712411/google-cloud/) | 129 | 129 | 2026-09-17 | 2026-12-26 |
| [Qwen](https://deployedbyai.com/log/company/abb905e81511/qwen/) | 114 | 114 | 2026-09-29 | 2026-12-30 |
| [LiteLLM](https://deployedbyai.com/log/company/e6e88af05f6d/litellm/) | 92 | 92 | 2026-09-22 | 2026-12-29 |
| [NVIDIA](https://deployedbyai.com/log/company/c0c1c2efa10a/nvidia/) | 78 | 78 | 2026-08-20 | 2026-12-19 |
| [Ultralytics](https://deployedbyai.com/log/company/cc7ab7c8cefb/ultralytics/) | 77 | 77 | 2026-10-01 | 2026-12-29 |

## Rows per week, the 8 newest ISO weeks

A row counts in the Monday to Sunday week of its listed date: the date of the edition that carried it, or its publisher's date where no edition did, as the record's own week pages count it. The newest week is the one holding the newest listed date.

| Week | Monday to Sunday | Rows | With a publisher's date | Placed by their edition |
|---|---|---:|---:|---:|
| [2026-W53](https://deployedbyai.com/log/week/2026-W53/) (in progress) | 2026-12-28 to 2027-01-03 | 51 | 51 | 0 |
| [2026-W52](https://deployedbyai.com/log/week/2026-W52/) | 2026-12-21 to 2026-12-27 | 330 | 330 | 0 |
| [2026-W51](https://deployedbyai.com/log/week/2026-W51/) | 2026-12-14 to 2026-12-20 | 642 | 642 | 0 |
| [2026-W50](https://deployedbyai.com/log/week/2026-W50/) | 2026-12-07 to 2026-12-13 | 536 | 536 | 0 |
| [2026-W49](https://deployedbyai.com/log/week/2026-W49/) | 2026-11-30 to 2026-12-06 | 457 | 457 | 0 |
| [2026-W48](https://deployedbyai.com/log/week/2026-W48/) | 2026-11-23 to 2026-11-29 | 287 | 287 | 0 |
| [2026-W47](https://deployedbyai.com/log/week/2026-W47/) | 2026-11-16 to 2026-11-22 | 491 | 491 | 0 |
| [2026-W46](https://deployedbyai.com/log/week/2026-W46/) | 2026-11-09 to 2026-11-15 | 358 | 358 | 0 |

## Rows per month

A row counts in the month of its listed date, as above.

| Month | Rows | With a publisher's date | Placed by their edition |
|---|---:|---:|---:|
| [December 2026](https://deployedbyai.com/log/month/2026-12/) | 1,955 | 1,955 | 0 |
| [November 2026](https://deployedbyai.com/log/month/2026-11/) | 1,470 | 1,470 | 0 |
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
| Total | 5,671 | 5,665 | 6 |

## The 10 rows added most recently

Added is the day the row entered the record, on Eastern Time, not the day the thing shipped.

| Added (ET) | Company | Row | Source |
|---|---|---|---|
| 2026-12-30 | [Fireworks AI](https://deployedbyai.com/log/company/02f8e2ec3249/fireworks-ai/) | [GLM 5.4 on Fireworks Spot](https://deployedbyai.com/log/7af7ba8bad19/glm-5-4-on-fireworks-spot/?k=data) | [Fireworks AI, GLM 5.4 on Fireworks Spot](https://docs.fireworks.ai/updates/changelog#2026-12-28) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Autoresearch in Workstreams](https://deployedbyai.com/log/83e22501fc08/autoresearch-in-workstreams/?k=data) | [Factory, Autoresearch in Workstreams](https://factory.com/news/autoresearch) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Factory CLI/Desktop v1.24.0](https://deployedbyai.com/log/cfc32ab0f11c/factory-cli-desktop-v1-24-0/?k=data) | [Factory, Factory CLI/Desktop v1.24.0](https://docs.factory.com/changelog/release-notes#v1.24.0) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Factory CLI/Desktop v1.25.0](https://deployedbyai.com/log/46cee7a39217/factory-cli-desktop-v1-25-0/?k=data) | [Factory, Factory CLI/Desktop v1.25.0](https://docs.factory.com/changelog/release-notes#v1.25.0) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Factory CLI/Desktop v1.26.0](https://deployedbyai.com/log/cfd5f60fa5ed/factory-cli-desktop-v1-26-0/?k=data) | [Factory, Factory CLI/Desktop v1.26.0](https://docs.factory.com/changelog/release-notes#v1.26.0) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Factory CLI/Desktop v1.27.0](https://deployedbyai.com/log/4c444e7ee59f/factory-cli-desktop-v1-27-0/?k=data) | [Factory, Factory CLI/Desktop v1.27.0](https://docs.factory.com/changelog/release-notes#v1.27.0) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Factory CLI/Desktop v1.28.0](https://deployedbyai.com/log/7f8356678f73/factory-cli-desktop-v1-28-0/?k=data) | [Factory, Factory CLI/Desktop v1.28.0](https://docs.factory.com/changelog/release-notes#v1.28.0) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Factory CLI/Desktop v1.29.0](https://deployedbyai.com/log/5d737af55ffe/factory-cli-desktop-v1-29-0/?k=data) | [Factory, Factory CLI/Desktop v1.29.0](https://docs.factory.com/changelog/release-notes#v1.29.0) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Factory CLI/Desktop v1.30.0](https://deployedbyai.com/log/c3d9275bfa64/factory-cli-desktop-v1-30-0/?k=data) | [Factory, Factory CLI/Desktop v1.30.0](https://docs.factory.com/changelog/release-notes#v1.30.0) |
| 2026-12-30 | [Factory](https://deployedbyai.com/log/company/b266d424f108/factory/) | [Factory CLI/Desktop v1.31.0](https://deployedbyai.com/log/2e0956885a99/factory-cli-desktop-v1-31-0/?k=data) | [Factory, Factory CLI/Desktop v1.31.0](https://docs.factory.com/changelog/release-notes#v1.31.0) |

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
| `row_key` | 5,671 | The row's key: 12 lowercase hexadecimal characters, drawn at random when the row enters the record and kept for the life of the row. |
| `company` | 5,671 | The name of the company the row is filed under, as its company page names it. |
| `subject` | 5,671 | What the row is about, in a few words: the heading of the row's own page. |
| `what_shipped` | 5,671 | The row's one sentence on what shipped, as its own page prints it. |
| `lane` | 5,521 | The lane the row is filed in: Models and APIs; Tools and products; Robotics, hardware and chips; Breakthroughs; Funding and acquisitions. Null for an edition's lead, which is filed in no lane. |
| `edition_n` | 675 | The number of the edition that carried the row. Null for a row no edition has carried. |
| `edition_date` | 675 | The date of the edition that carried the row, as YYYY-MM-DD. Null for a row no edition has carried. |
| `published_date` | 5,665 | The date the publisher's own page gives, as YYYY-MM-DD, kept when an edition later carries the row. Null where the record holds none for the row. A row that entered the record with an edition is dated by its edition either way. |
| `date_label` | 5,671 | The row's date in words: Published and the publisher's date on a row no edition has carried; otherwise Edition, the edition's number, a comma and the edition's date. A row whose publisher's date has not yet come in New York carries, in place of that date, the words its own page prints for it until that day. |
| `source` | 5,671 | The source the row cites, in words: the publisher and its page, as the row's source line prints it. |
| `source_url` | 5,671 | The URL of the publisher's own page the row is sourced to. |
| `record_url` | 5,671 | The row's own page on The Deploy Log, with ?k=data, the key that marks a visit as coming from this file. |
| `added_at` | 5,671 | When the row entered the record, an ISO 8601 timestamp in UTC. It is not the day the thing shipped. |
| `models` | 486 | The ids of the AI models the row's subject names and, where the subject opens with a Claude version and no model, the two or more its what_shipped lists at that version, read by the matcher the model pages use, in the order the row names them: each is the 12 lowercase hexadecimal characters of the model's page, the page at /log/model/ followed by that id. A model has a page only when rows from 2 or more companies name it; one below that still carries its id here, and the week and month pages count it among the models seen for the first time. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `platforms` | 834 | The ids of the platforms the row's subject or what_shipped names (the subject alone for MCP servers), or whose own source is a model's page on the platform whose file list held weight files when last read (read when the row is admitted and again every day), read by the matcher the platform pages use, in the order of the record's list of platforms: each is the 12 lowercase hexadecimal characters of the platform's page, the page at /log/platform/ followed by that id. A platform has a page only when 10 or more rows from 2 or more companies name it, 10 or more of them from companies other than its owners, except Google AI Studio, Microsoft Foundry and Google Antigravity, where their owners' rows count too; one below that still carries its id here. A row that names a platform did not necessarily ship on it. Empty when the row names none. In the CSV, the ids joined by semicolons. |
| `updated` | 5,671 | When the row was last written, an ISO 8601 timestamp in UTC: the instant it entered the record, or the instant it was last written again, as when an edition that carries it enters the record. Null where the record holds only a day for it. Each page that lists rows gives, as the day it last changed, New York's day of the newest of these among its rows; a row's own page gives that day or the day the row is dated, whichever is later. It is not the day the thing shipped. |
| `kind` | 5,671 | How the row entered the record: backfill, a release read from the publisher's own page and dated by the publisher's date; edition_lead or edition_row, an item a Saturday edition carried, dated by the edition, including a publisher's row an edition later carried, which keeps its published_date. |

## Cite this

`CITATION.cff` in this repository gives the record's title, author, license and URL.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution: The Deploy Log, deployedbyai, https://deployedbyai.com/log/, licensed CC BY 4.0
