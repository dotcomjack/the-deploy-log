# AG-UI in The Deploy Log

12 rows in The Deploy Log are filed under AG-UI. Every one carries a publisher's date, from November 21, 2026 to December 28, 2026.

The same rows are on [the AG-UI page of the record](https://deployedbyai.com/log/company/fe8541e540cc/ag-ui/?k=repo).

## December 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-12-28 | [AG-UI release 2026-12-28](https://deployedbyai.com/log/a9b0014c0b74/ag-ui-release-2026-12-28/?k=repo) | AG-UI published @ag-ui/client 1.0.9, @ag-ui/core 1.0.9, @ag-ui/aws-strands 1.0.4 and ag-ui-protocol 1.0.1, capping HTTP error payloads at 64 KiB and stopping validation at the first invalid array item. | [AG-UI, AG-UI release 2026-12-28](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-28) |
| 2026-12-24 | [AG-UI 1.0.8](https://deployedbyai.com/log/35630e3ab51f/ag-ui-1-0-8/?k=repo) | AG-UI client, core, encoder and proto 1.0.8 published to npm; client now requires fast-json-patch 3.2.0 and skips deltas on inherited keys. | [AG-UI, AG-UI 1.0.8](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-24) |
| 2026-12-22 | [AG-UI 1.0.7](https://deployedbyai.com/log/fd356d28954a/ag-ui-1-0-7/?k=repo) | AG-UI client 1.0.7 caps JSON Patch copies at 1,000,000 values and 16 MiB per run and makes HttpAgent refuse redirects. | [AG-UI, AG-UI 1.0.7](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-22) |
| 2026-12-20 | [AG-UI release 2026-12-20](https://deployedbyai.com/log/d167629b06fd/ag-ui-release-2026-12-20/?k=repo) | Published @ag-ui/langgraph 0.0.50 and @ag-ui/client, core, encoder and proto 1.0.6 with stream cancellation, RUN\_ERROR and snapshot fixes. | [AG-UI, AG-UI release 2026-12-20](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-20) |
| 2026-12-18 | [AG-UI Claude Agent SDK](https://deployedbyai.com/log/7f4ca9325c39/ag-ui-claude-agent-sdk/?k=repo) | AG-UI's Claude Agent SDK packages 0.0.11 and 0.3.1 now require the bundled Claude Code CLI 2.1.350 at runtime, with one-way session upgrades and unverified history rejected. | [AG-UI, AG-UI Claude Agent SDK](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-18) |
| 2026-12-15 | [ag\_ui\_antigravity 0.2.2](https://deployedbyai.com/log/c9cfed4ac49c/ag-ui-antigravity-0-2-2/?k=repo) | ag\_ui\_antigravity 0.2.2 fixes MCP tool-approval prompts for frontend tools with matching names, requires google-antigravity 0.1.9, and moves the demo server to port 8029. | [AG-UI, ag\_ui\_antigravity 0.2.2](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-15) |
| 2026-12-14 | [AG-UI LangGraph adapter 0.0.49](https://deployedbyai.com/log/34d35fe49080/ag-ui-langgraph-adapter-0-0-49/?k=repo) | @ag-ui/langgraph 0.0.49 reconnects to active runs and resumes from the last received event after interrupted streams, and raises minimum @langchain/langgraph-sdk to 1.12.10 and @langchain/core to 1.3.2. | [AG-UI, AG-UI LangGraph adapter 0.0.49](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-14) |
| 2026-12-08 | [ag\_ui\_strands 1.2.0](https://deployedbyai.com/log/3cbe360fb89a/ag-ui-strands-1-2-0/?k=repo) | ag\_ui\_strands 1.2.0 adds StrandsHarnessAgent, which builds one harness per thread via create\_harness and serves it over AG-UI, with approval gates as tool\_call interrupts. | [AG-UI, ag\_ui\_strands 1.2.0](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-08) |
| 2026-12-03 | [AG-UI cloudflare-agents](https://deployedbyai.com/log/6dddc8ebb816/ag-ui-cloudflare-agents/?k=repo) | @ag-ui/cloudflare-agents 0.2.0 adds approvalValues with run.approvalValue(toolCallId), one-at-a-time approval claiming, and records {} initial state; approvals with a value but no schema now return INVALID\_RESUME. | [AG-UI, AG-UI cloudflare-agents](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-03) |
| 2026-12-01 | [AG-UI ADK run guidance](https://deployedbyai.com/log/abd6e4de93bc/ag-ui-adk-run-guidance/?k=repo) | ag\_ui\_adk 0.15.0 adds OpenBot run guidance v1 for standalone Python ADK agents, giving authorized callers role and tool guidance on each model request, enabled by default in the FastAPI example. | [AG-UI, AG-UI ADK run guidance](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-12-01) |

## November 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-11-27 | [AG-UI adapters 2.1.0 / 0.1.0](https://deployedbyai.com/log/65c2770d1e71/ag-ui-adapters-2-1-0-0-1-0/?k=repo) | @ag-ui/mastra 2.1.0 and ag-ui-langgraph 0.1.0 add per-run guidance and capability discovery, with run guidance on by default for in-process agents. | [AG-UI, AG-UI adapters 2.1.0 / 0.1.0](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-11-27) |
| 2026-11-21 | [AG-UI release 2026-11-21](https://deployedbyai.com/log/efa6957dc032/ag-ui-release-2026-11-21/?k=repo) | Published @ag-ui/langgraph 0.0.47, ag-ui-langgraph 0.0.48, ag-ui-openai-agents 0.2.0 and ag\_ui\_adk 0.14.0, adding a durability agent option and closing an auth bypass. | [AG-UI, AG-UI release 2026-11-21](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release%2F2026-11-21) |
