from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.strategy_prompt import WALK_FORWARD_VALIDATION_AGENT_PROMPT
from langchain.agents import create_agent


agent = create_agent(llm=load_llm(),
                    system_prompt=WALK_FORWARD_VALIDATION_AGENT_PROMPT,
                    tools=[])



