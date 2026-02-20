# Technical Specification

**Windsurf Prompt**: Click CLI. No UI deps. Rich for tables.

## CLI Commands
```bash
sales-agent ingest FILE    # Add CRM episodes
sales-agent query TEXT     # Hybrid search
sales-agent agent PROMPT   # Full agent run
```
## Code stub
```python
# cli.py
import click
from rich.console import Console

@click.group()
def cli():
    pass

@cli.command()
@click.argument('query')
async def query(query: str):
    graph = Graphiti(...)
    results = await graph.search(query)
    console = Console()
    console.print_json(results)  # Temporal facts table
```
## Agent output format
```json
{
  "context": "Jess: Nike 42 (valid_since: 2026-02-18)",
  "recommendation": "Pitch Air Max",
  "reasoning": "Pref changed from Adidas"
}
```
