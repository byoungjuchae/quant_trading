from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.execution_prompt import EXECUTION_AUDIT_AGENT_PROMPT
from langchain.agents import create_agent


agent = create_agent(llm=load_llm(),
                    system_prompt=EXECUTION_AUDIT_AGENT_PROMPT,
                    tools=[])



