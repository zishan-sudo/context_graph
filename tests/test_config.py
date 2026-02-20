import os

import pytest

from sales_agent.config import Config


def test_config_from_env(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("NEO4J_URI", "bolt://test:7687")
    monkeypatch.setenv("NEO4J_USER", "test_user")
    monkeypatch.setenv("NEO4J_PASSWORD", "test_pass")
    
    config = Config.from_env()
    
    assert config.openai_api_key == "test-key"
    assert config.neo4j_uri == "bolt://test:7687"
    assert config.neo4j_user == "test_user"
    assert config.neo4j_password == "test_pass"


def test_config_defaults(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("NEO4J_URI", raising=False)
    monkeypatch.delenv("NEO4J_USER", raising=False)
    monkeypatch.delenv("NEO4J_PASSWORD", raising=False)
    
    config = Config.from_env()
    
    assert config.openai_api_key == ""
    assert config.neo4j_uri == "bolt://localhost:7687"
    assert config.neo4j_user == "neo4j"
    assert config.neo4j_password == "password123"


def test_config_validate_missing_api_key():
    config = Config(
        openai_api_key="",
        neo4j_uri="bolt://localhost:7687",
        neo4j_user="neo4j",
        neo4j_password="password",
        langfuse_public_key=None,
        langfuse_secret_key=None,
        langfuse_host=None
    )
    
    with pytest.raises(ValueError, match="OPENAI_API_KEY is required"):
        config.validate()


def test_config_validate_with_api_key():
    config = Config(
        openai_api_key="sk-test",
        neo4j_uri="bolt://localhost:7687",
        neo4j_user="neo4j",
        neo4j_password="password",
        langfuse_public_key=None,
        langfuse_secret_key=None,
        langfuse_host=None
    )
    
    config.validate()
