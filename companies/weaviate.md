# Weaviate in The Deploy Log

16 rows in The Deploy Log are filed under Weaviate. Every one carries a publisher's date, from October 28, 2026 to December 10, 2026.

The same rows are on [the Weaviate page of the record](https://deployedbyai.com/log/company/d55d3deea995/weaviate/?k=repo).

## December 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-12-10 | [Weaviate v1.40.12](https://deployedbyai.com/log/18b3eae48098/weaviate-v1-40-12/?k=repo) | Weaviate v1.40.12 backports the fix for filtered aggregation on references, speeding them up by up to 70%, plus RBAC and base URL fixes. | [Weaviate, Weaviate v1.40.12](https://github.com/weaviate/weaviate/releases/tag/v1.40.12) |
| 2026-12-10 | [Weaviate v1.41.3](https://deployedbyai.com/log/fb3e32f2cfb1/weaviate-v1-41-3/?k=repo) | Weaviate v1.41.3 fixes filtered aggregation on references and speeds them up by up to 70%, with RBAC group prefix and base URL range fixes. | [Weaviate, Weaviate v1.41.3](https://github.com/weaviate/weaviate/releases/tag/v1.41.3) |
| 2026-12-09 | [Weaviate v1.39.18](https://deployedbyai.com/log/ad594815d0e9/weaviate-v1-39-18/?k=repo) | Weaviate v1.39.18 ships fixes including a reindex tenant stall cut from 8.7 s to 58 µs at 1M tenants, plus a new DigitalOcean reranker module. | [Weaviate, Weaviate v1.39.18](https://github.com/weaviate/weaviate/releases/tag/v1.39.18) |
| 2026-12-08 | [Weaviate v1.40.11](https://deployedbyai.com/log/e11a8a9af800/weaviate-v1-40-11/?k=repo) | Weaviate v1.40.11 adds a reranker-digitalocean module, requires read\_data on MCP hybrid filter collections, and cuts reindex scheduler pass from 14.5 s to 22 µs. | [Weaviate, Weaviate v1.40.11](https://github.com/weaviate/weaviate/releases/tag/v1.40.11) |
| 2026-12-08 | [Weaviate v1.41.2](https://deployedbyai.com/log/0571f7b233e1/weaviate-v1-41-2/?k=repo) | Weaviate v1.41.2 adds a reranker-digitalocean module, with default models settable via env vars and the server key kept on allowed hosts. | [Weaviate, Weaviate v1.41.2](https://github.com/weaviate/weaviate/releases/tag/v1.41.2) |
| 2026-12-04 | [Weaviate v1.40.10](https://deployedbyai.com/log/7cddee013431/weaviate-v1-40-10/?k=repo) | Weaviate v1.40.10 is released. Its notes include "fix(hfresh): keep tenants with the same name in different collections on their own task queues". | [Weaviate, Weaviate v1.40.10](https://github.com/weaviate/weaviate/releases/tag/v1.40.10) |
| 2026-12-04 | [Weaviate v1.40.9](https://deployedbyai.com/log/626f0e1845b0/weaviate-v1-40-9/?k=repo) | Weaviate v1.40.9 ships fixes only, including module base URL validation, ref2vec centroid recomputation on reference changes, and MCP tool-call refusal for forbidden operational modes. | [Weaviate, Weaviate v1.40.9](https://github.com/weaviate/weaviate/releases/tag/v1.40.9) |
| 2026-12-04 | [Weaviate v1.41.1](https://deployedbyai.com/log/8c512a2b469b/weaviate-v1-41-1/?k=repo) | Weaviate v1.41.1 ships fixes including surfacing caller-side vectorizer errors as 422 and shedding as 429, and dropping dimensions validation from text2vec-openai class settings. | [Weaviate, Weaviate v1.41.1](https://github.com/weaviate/weaviate/releases/tag/v1.41.1) |

## November 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-11-23 | [Weaviate v1.41.0](https://deployedbyai.com/log/e1fb0a9802cd/weaviate-v1-41-0/?k=repo) | Weaviate v1.41.0 adds namespaces with control-plane and data isolation, ContainsAny performance improvements, semi-automatic shard rebalancing and reranking with decision models. | [Weaviate, Weaviate v1.41.0](https://github.com/weaviate/weaviate/releases/tag/v1.41.0) |
| 2026-11-19 | [Weaviate v1.39.17](https://deployedbyai.com/log/388009a3fafb/weaviate-v1-39-17/?k=repo) | Weaviate v1.39.17 with reindex fixes, aggregate performance improvements, and GraphQL alias resolution fix. | [Weaviate, Weaviate v1.39.17](https://github.com/weaviate/weaviate/releases/tag/v1.39.17) |
| 2026-11-19 | [Weaviate v1.40.6](https://deployedbyai.com/log/6e4cee4c79d2/weaviate-v1-40-6/?k=repo) | Weaviate v1.40.6 ships reindexing reliability fixes, security fixes, and faster aggregations, including 100k tenants starting in 6s instead of 16min. | [Weaviate, Weaviate v1.40.6](https://github.com/weaviate/weaviate/releases/tag/v1.40.6) |
| 2026-11-10 | [Weaviate 1.38.25](https://deployedbyai.com/log/43fe9d0636ef/weaviate-1-38-25/?k=repo) | Weaviate 1.38.25 fixes RBAC role and permission checks, narrows base URL usage for Weaviate Embeddings modules, and bumps golang.org/x/net to v0.62.0. | [Weaviate, Weaviate 1.38.25](https://github.com/weaviate/weaviate/releases/tag/v1.38.25) |
| 2026-11-10 | [Weaviate v1.39.16](https://deployedbyai.com/log/934a3fa9e362/weaviate-v1-39-16/?k=repo) | Fixes for schema reindex property improvements and the Weaviate Embeddings module. | [Weaviate, Weaviate v1.39.16](https://github.com/weaviate/weaviate/releases/tag/v1.39.16) |
| 2026-11-10 | [Weaviate v1.40.5](https://deployedbyai.com/log/f06a06b22047/weaviate-v1-40-5/?k=repo) | Weaviate v1.40.5 fixes schema reindex property handling, Weaviate Embeddings module base URL usage, backup dedupe defaults and permission checks. | [Weaviate, Weaviate v1.40.5](https://github.com/weaviate/weaviate/releases/tag/v1.40.5) |
| 2026-11-05 | [Weaviate v1.40.4](https://deployedbyai.com/log/bdf30254c6a4/weaviate-v1-40-4/?k=repo) | Weaviate v1.40.4 ships runtime reindex reliability and RBAC fixes, with no new features or breaking changes. | [Weaviate, Weaviate v1.40.4](https://github.com/weaviate/weaviate/releases/tag/v1.40.4) |

## October 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-10-28 | [Weaviate v1.40.3](https://deployedbyai.com/log/8a21bbfdf84f/weaviate-v1-40-3/?k=repo) | Weaviate v1.40.3 fixes backup auth, telemetry timeouts, inverted index writes, shutdown cycles, and geo index queue deletion. | [Weaviate, Weaviate v1.40.3](https://github.com/weaviate/weaviate/releases/tag/v1.40.3) |
