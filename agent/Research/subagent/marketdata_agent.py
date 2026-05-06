from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.research_supervisor_prompt import MARKET_DATA_AGENT_PROMPT
from langchain.agents import create_agent


agent = create_agent(llm=load_llm(),
                    system_prompt=MARKET_DATA_AGENT_PROMPT,
                    tools=[])


