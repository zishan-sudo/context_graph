# Feature List – CLI MVP

## Core [Windsurf Priority]
- [ ] uv pyproject.toml (no streamlit)
- [ ] Mock CRM JSON generator (100 events)
- [ ] Click CLI: ingest/query/agent
- [ ] Graphiti ingest/search
- [ ] LangGraph agent → JSON stdout
- [ ] LangFuse tracing (CLI opt)
- [ ] pytest + rich tables
- [ ] docker-compose.yml

## Demo Script
```bash
#!/bin/bash
uv run sales-agent ingest mocks.json
uv run sales-agent agent "Prep Jess" | jq
