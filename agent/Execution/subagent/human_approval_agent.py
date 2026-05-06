from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.execution_prompt import HUMAN_APPROVAL_AGENT_PROMPT
from langchain.agents import create_agent


agent = create_agent(llm=load_llm(),
                    system_prompt=HUMAN_APPROVAL_AGENT_PROMPT,
                    tools=[])



