from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.research_supervisor_prompt import RESEARCH_SUPERVISOR_PROMPT
from quant_trading.agent.Research.subagent.Macro_Agent import agent as macro_agent
from quant_trading.agent.Research.subagent.marketdata_agent import agent as marketdata_agent    
from quant_trading.agent.Research.subagent.news_agent import agent as news_agent
from quant_trading.agent.Research.subagent.Signal_Research_Agent import agent as signal_research_agent
from langgraph_supervisor import create_supervisor




supervisor = create_supervisor([macro_agent, marketdata_agent, news_agent, signal_research_agent],
                               llm=load_llm(),
                               system_prompt=RESEARCH_SUPERVISOR_PROMPT)