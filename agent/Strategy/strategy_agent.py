from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.strategy_prompt import STRATEGY_SUPERVISOR_PROMPT
from quant_trading.agent.Strategy.subagent.backtest_agent import agent as backtest_agent
from quant_trading.agent.Strategy.subagent.feature_engineering_agent import agent as feature_engineering_agent    
from quant_trading.agent.Strategy.subagent.strategy_generation_agent import agent as strategy_generation_agent
from quant_trading.agent.Strategy.subagent.walk_forward_validation_agent import agent as walk_forward_validation_agent
from langgraph_supervisor import create_supervisor




supervisor = create_supervisor([backtest_agent, feature_engineering_agent, strategy_generation_agent, walk_forward_validation_agent],
                               llm=load_llm(),
                               system_prompt=STRATEGY_SUPERVISOR_PROMPT)