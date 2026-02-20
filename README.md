# Acto Field Sales Context Graph (CLI)

A CLI-based sales assistant powered by Graphiti temporal knowledge graphs and LangGraph agents. Track customer preferences, meetings, and interactions with full temporal context.

## Features

- **Temporal Knowledge Graph**: Track customer interactions with valid/invalid timestamps
- **CRM Data Ingestion**: Import events from JSON with automatic entity extraction
- **Hybrid Search**: Query customer context using semantic + keyword search
- **AI Sales Agent**: Get intelligent recommendations based on customer history
- **Mock Data Generator**: Create realistic test data for development

## Requirements

- Python 3.11+
- Docker (for Neo4j 5.26+)
- OpenAI API key

## Installation

1. Clone the repository and install dependencies:
```bash
uv sync --dev
```

2. Copy the environment template and add your OpenAI API key:
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

3. Start Neo4j database:
```bash
docker-compose up -d
```

Wait ~30 seconds for Neo4j to be healthy. Check status:
```bash
docker ps | grep neo4j
```

## Usage

### Generate Mock CRM Data

```bash
uv run python -m sales_agent.mock_data
# Creates mock_data.json with 100 sample events
```

### Ingest CRM Events

```bash
uv run sales-agent ingest mock_data.json
```

This processes events and builds the temporal knowledge graph. Progress is shown every 10 events.

### Query Customer Context

```bash
uv run sales-agent query "Jess preferences"
```

Returns JSON with temporal facts:
```json
{
  "query": "Jess preferences",
  "facts": [
    {
      "uuid": "...",
      "fact": "Jess's current preference is for Nike Air Max in size 43.",
      "valid_at": "2025-11-25T22:12:49+00:00",
      "invalid_at": null,
      "created_at": "2026-02-18T16:24:35.851275+00:00",
      "episodes": 1
    }
  ],
  "latency": "1054ms"
}
```

### Run AI Sales Agent

```bash
uv run sales-agent agent "Prep for meeting with Jess"
```

Returns structured recommendations:
```json
{
  "prompt": "Prep for meeting with Jess",
  "response": "{\n  \"context\": {...},\n  \"recommendation\": [...],\n  \"reasoning\": \"...\"\n}",
  "timestamp": "2026-02-18T17:26:39.027317"
}
```

## CLI Commands

```bash
# Show all commands
uv run sales-agent --help

# Command-specific help
uv run sales-agent ingest --help
uv run sales-agent query --help
uv run sales-agent agent --help
```

## Testing

Run the test suite:
```bash
uv run pytest tests/ -v
```

All tests include:
- Mock data generation validation
- Configuration management
- CLI command interface
- Event structure verification

## Architecture

- **CLI**: Click-based command interface (`sales_agent/cli.py`)
- **Graphiti Client**: Neo4j temporal graph wrapper (`sales_agent/graphiti_client.py`)
- **LangGraph Agent**: ReAct agent with context search tool (`sales_agent/agent.py`)
- **Mock Data**: Realistic CRM event generator (`sales_agent/mock_data.py`)

## Performance

- Target latency: <200ms for queries
- Ingest: ~10 events processed per batch
- Neo4j 5.26+ required for vector similarity

## Development

Format code:
```bash
uv run ruff format .
```

Lint code:
```bash
uv run ruff check .
```

## License

MIT
