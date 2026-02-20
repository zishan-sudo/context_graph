from click.testing import CliRunner

from sales_agent.cli import cli


def test_cli_help():
    runner = CliRunner()
    result = runner.invoke(cli, ['--help'])
    
    assert result.exit_code == 0
    assert 'ingest' in result.output
    assert 'query' in result.output
    assert 'agent' in result.output


def test_ingest_help():
    runner = CliRunner()
    result = runner.invoke(cli, ['ingest', '--help'])
    
    assert result.exit_code == 0
    assert 'FILE' in result.output


def test_query_help():
    runner = CliRunner()
    result = runner.invoke(cli, ['query', '--help'])
    
    assert result.exit_code == 0
    assert 'QUERY_TEXT' in result.output


def test_agent_help():
    runner = CliRunner()
    result = runner.invoke(cli, ['agent', '--help'])
    
    assert result.exit_code == 0
    assert 'PROMPT' in result.output


def test_ingest_missing_file():
    runner = CliRunner()
    result = runner.invoke(cli, ['ingest', 'nonexistent.json'])
    
    assert result.exit_code != 0
