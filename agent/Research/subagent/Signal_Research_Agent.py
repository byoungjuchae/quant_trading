from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.research_supervisor_prompt import SIGNAL_RESEARCH_AGENT_PROMPT
from langchain.agents import create_agent


agent = create_agent(llm=load_llm(),
                    system_prompt=SIGNAL_RESEARCH_AGENT_PROMPT,
                    tools=[])


