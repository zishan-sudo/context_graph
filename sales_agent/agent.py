from datetime import datetime
from typing import Any

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from sales_agent.config import Config
from sales_agent.graphiti_client import GraphitiClient


class SalesAgent:
    def __init__(self, config: Config):
        self.config = config
        self.graphiti_client = GraphitiClient(config)
        self.agent = None
    
    async def initialize(self):
        await self.graphiti_client.initialize()
        
        @tool
        async def search_customer_context(query: str) -> str:
            """Search the customer context graph for relevant facts about customers, preferences, meetings, and interactions."""
            results = await self.graphiti_client.search(query, num_results=10)
            
            if not results:
                return "No relevant context found."
            
            context_parts = []
            for fact in results:
                valid_at = fact.get('valid_at', 'unknown')
                fact_text = fact.get('fact', '')
                context_parts.append(f"- {fact_text} (valid since: {valid_at})")
            
            return "\n".join(context_parts)
        
        model = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0,
            api_key=self.config.openai_api_key
        )
        
        tools = [search_customer_context]
        
        system_prompt = """You are a helpful sales assistant with access to a customer context graph.
Your job is to help sales representatives by:
1. Retrieving relevant customer information and preferences
2. Analyzing customer interaction history
3. Providing actionable recommendations based on temporal facts
4. Identifying preference changes and trends

Always search the context graph before making recommendations.
Provide your response in a structured JSON format with:
- context: Key facts retrieved from the graph
- recommendation: Specific action items
- reasoning: Why this recommendation makes sense

Be concise and actionable."""
        
        self.agent = create_react_agent(
            model,
            tools,
            prompt=system_prompt
        )
    
    async def run(self, prompt: str) -> dict[str, Any]:
        if not self.agent:
            raise RuntimeError("Agent not initialized. Call initialize() first.")
        
        result = await self.agent.ainvoke(
            {"messages": [HumanMessage(content=prompt)]}
        )
        
        messages = result.get("messages", [])
        final_response = messages[-1].content if messages else "No response generated"
        
        return {
            "prompt": prompt,
            "response": final_response,
            "timestamp": datetime.now().isoformat()
        }
    
    async def close(self):
        await self.graphiti_client.close()
