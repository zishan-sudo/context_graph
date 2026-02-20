
## prd.md (CLI Update)
```markdown
# Product Requirements Document

**Windsurf Prompt**: CLI demo script generates sample runs → README GIF via asciinema.

## Usage Flow
$ uv run sales-agent ingest crm.json
$ uv run sales-agent query "Jess pref"
→ {"facts": [...], "latency": "120ms"}

## Success: <200ms end-to-end CLI.
