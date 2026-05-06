from quant_trading.agent.utils import load_llm
from quant_trading.agent.prompt.execution_prompt import EXECUTION_SUPERVISOR_PROMPT
from quant_trading.agent.Execution.subagent.broker_api_agent import agent as broker_api_agent
from quant_trading.agent.Execution.subagent.execution_audit_agent import agent as execution_audit_agent    
from quant_trading.agent.Execution.subagent.human_approval_agent import agent as human_approval_agent
from quant_trading.agent.Execution.subagent.order_planning_agent import agent as order_planning_agent
from quant_trading.agent.Execution.subagent.pretrade_check_agent import agent as pretrade_check_agent
from quant_trading.agent.Execution.subagent.trade_confirmation_agent import agent as trade_confirmation_agent
from quant_trading.agent.Execution.subagent.order_recovery_agent import agent as order_recovery_agent
from langgraph_supervisor import create_supervisor




supervisor = create_supervisor([broker_api_agent, execution_audit_agent, human_approval_agent, order_planning_agent, pretrade_check_agent, trade_confirmation_agent, order_recovery_agent],
                               llm=load_llm(),
                               system_prompt=EXECUTION_SUPERVISOR_PROMPT)