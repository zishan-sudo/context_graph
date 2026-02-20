from datetime import datetime, timezone

from graphiti_core import Graphiti
from graphiti_core.nodes import EpisodeType

from sales_agent.config import Config


class GraphitiClient:
    def __init__(self, config: Config):
        self.config = config
        self.client = Graphiti(
            uri=config.neo4j_uri,
            user=config.neo4j_user,
            password=config.neo4j_password,
        )
    
    async def initialize(self):
        await self.client.build_indices_and_constraints()
    
    async def add_episode(
        self,
        content: str,
        source_description: str,
        reference_time: str | None = None,
        group_id: str = "sales_crm"
    ):
        if reference_time:
            ref_time = datetime.fromisoformat(reference_time.replace('Z', '+00:00'))
            if ref_time.tzinfo is None:
                ref_time = ref_time.replace(tzinfo=timezone.utc)
        else:
            ref_time = datetime.now(timezone.utc)
        
        result = await self.client.add_episode(
            name=source_description,
            episode_body=content,
            source=EpisodeType.text,
            source_description=source_description,
            reference_time=ref_time,
            group_id=group_id
        )
        
        return result
    
    async def search(
        self,
        query: str,
        group_ids: list[str] | None = None,
        num_results: int = 10
    ) -> list[dict]:
        if group_ids is None:
            group_ids = ["sales_crm"]
        
        results = await self.client.search(
            query=query,
            group_ids=group_ids,
            num_results=num_results
        )
        
        facts = []
        for edge in results:
            fact_dict = {
                "uuid": edge.uuid,
                "fact": edge.fact,
                "valid_at": edge.valid_at.isoformat() if edge.valid_at else None,
                "invalid_at": edge.invalid_at.isoformat() if edge.invalid_at else None,
                "created_at": edge.created_at.isoformat() if edge.created_at else None,
                "episodes": len(edge.episodes) if hasattr(edge, 'episodes') else 0
            }
            facts.append(fact_dict)
        
        return facts
    
    async def close(self):
        await self.client.close()
