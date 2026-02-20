import asyncio
import json
import sys
import time
from pathlib import Path

import click
from rich.console import Console
from rich.table import Table

from sales_agent.config import Config
from sales_agent.graphiti_client import GraphitiClient
from sales_agent.agent import SalesAgent

console = Console()


@click.group()
def cli():
    pass


@cli.command()
@click.argument('file', type=click.Path(exists=True, path_type=Path))
def ingest(file: Path):
    try:
        config = Config.from_env()
        config.validate()
        
        with open(file) as f:
            events = json.load(f)
        
        console.print(f"[cyan]Loading {len(events)} events from {file}...[/cyan]")
        
        asyncio.run(_ingest_events(config, events))
        
        console.print(f"[green]✓ Successfully ingested {len(events)} events[/green]")
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        sys.exit(1)


async def _ingest_events(config: Config, events: list[dict]):
    client = GraphitiClient(config)
    await client.initialize()
    
    try:
        for i, event in enumerate(events, 1):
            episode_text = _format_event_as_episode(event)
            await client.add_episode(
                content=episode_text,
                source_description=f"CRM Event {event['id']}",
                reference_time=event['timestamp']
            )
            
            if i % 10 == 0:
                console.print(f"[dim]Processed {i}/{len(events)} events...[/dim]")
    finally:
        await client.close()


def _format_event_as_episode(event: dict) -> str:
    customer = event['customer_name']
    company = event['company']
    event_type = event['event_type']
    details = event.get('details', {})
    
    if event_type == "preference_change":
        return (
            f"{customer} from {company} changed their preference from "
            f"{details.get('previous_preference')} to {details.get('new_preference')} "
            f"in size {details.get('size')}. Reason: {details.get('reason')}"
        )
    elif event_type == "meeting":
        return (
            f"Meeting with {customer} from {company} lasted {details.get('duration_minutes')} minutes. "
            f"Topics: {', '.join(details.get('topics', []))}. Outcome: {details.get('outcome')}"
        )
    elif event_type == "purchase":
        return (
            f"{customer} from {company} purchased {details.get('quantity')} "
            f"{details.get('product')} in size {details.get('size')} "
            f"for ${details.get('amount')}"
        )
    elif event_type == "inquiry":
        return (
            f"{customer} from {company} inquired: {details.get('question')}. "
            f"Response time: {details.get('response_time_hours')} hours"
        )
    else:
        return (
            f"Follow-up with {customer} from {company}: {details.get('action')}. "
            f"Response received: {details.get('response_received')}"
        )


@cli.command()
@click.argument('query_text')
def query(query_text: str):
    try:
        config = Config.from_env()
        config.validate()
        
        start_time = time.time()
        results = asyncio.run(_search_graph(config, query_text))
        latency_ms = int((time.time() - start_time) * 1000)
        
        output = {
            "query": query_text,
            "facts": results,
            "latency": f"{latency_ms}ms"
        }
        
        console.print_json(data=output)
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        sys.exit(1)


async def _search_graph(config: Config, query_text: str) -> list[dict]:
    client = GraphitiClient(config)
    await client.initialize()
    
    try:
        results = await client.search(query_text)
        return results
    finally:
        await client.close()


@cli.command()
@click.argument('prompt')
def agent(prompt: str):
    try:
        config = Config.from_env()
        config.validate()
        
        console.print(f"[cyan]Processing: {prompt}[/cyan]")
        
        result = asyncio.run(_run_agent(config, prompt))
        
        console.print_json(data=result)
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        sys.exit(1)


async def _run_agent(config: Config, prompt: str) -> dict:
    agent = SalesAgent(config)
    await agent.initialize()
    
    try:
        result = await agent.run(prompt)
        return result
    finally:
        await agent.close()


if __name__ == '__main__':
    cli()
