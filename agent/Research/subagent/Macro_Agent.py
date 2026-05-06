from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.research_supervisor_prompt import MACRO_AGENT_PROMPT
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from quant_trading.agent.Research.tools.Macro_Agent_tool import  MCP_SERVERS



async def setup_macro_agent():
    mcp_client = MultiServerMCPClient(MCP_SERVERS)
    tools = await mcp_client.get_tools()

    agent = create_agent(llm=load_llm(),
                        system_prompt=MACRO_AGENT_PROMPT,
                        tools=tools)

    return agent



if __name__ == "__main__":
    import asyncio
    agent = asyncio.run(setup_macro_agent())