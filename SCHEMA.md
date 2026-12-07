# Public automotive security wiki schema

This repository publishes the automotive cybersecurity subset of a larger private research wiki.

- Dated daily briefings live under `briefings/automotive/YYYY/MM/`.
- Recovered weekly editions live under `briefings/automotive/friday/YYYY/MM/`, use `cadence: friday`, and keep later source dispositions distinct from the historical prose.
- `sources/` contains metadata-only citation records; full captures are not republished.
- Every substantive claim should retain a canonical source URL and evidence boundary.
- Research, threat intelligence, vendor advisories, academic work, and automotive analysis remain distinct source families.
- Historical briefing snapshots are not silently rewritten.
- Confidence labels describe evidence strength, not exploit severity.

## Knowledge graph and readers

Use [the index](wiki/index.md) as the Markdown entry point. Use OpenShelf links between knowledge pages and relative Markdown file links when citing the raw source layer. Source records are evidence, not knowledge-page neighbors. The site derives backlinks and the machine-readable graph from explicit Markdown links, not from recurring words or aliases. Read [AGENTS.md](AGENTS.md) for ingestion and review practice.
