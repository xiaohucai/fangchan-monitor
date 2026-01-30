#!/usr/bin/env python3
"""
佛山房产交易数据监控智能体
功能：
1. 监控佛山房产交易网站，获取最新数据
2. 生成Excel报表
3. 发送邮件（带Excel附件）
"""
import os
import json
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langgraph.graph import MessagesState
from coze_coding_utils.runtime_ctx.context import default_headers
from storage.memory.memory_saver import get_memory_saver

# 导入工具
from tools.fangchan_monitor_tool import monitor_fangchan_data, generate_fangchan_excel
from tools.send_fangchan_report import send_fangchan_email_report

LLM_CONFIG = "config/agent_llm_config.json"

class AgentState(MessagesState):
    """智能体状态，使用默认的MessagesState"""
    pass

def build_agent(ctx=None):
    workspace_path = os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects")
    config_path = os.path.join(workspace_path, LLM_CONFIG)
    
    # 读取配置文件
    with open(config_path, 'r', encoding='utf-8') as f:
        cfg = json.load(f)
    
    api_key = os.getenv("COZE_WORKLOAD_IDENTITY_API_KEY")
    base_url = os.getenv("COZE_INTEGRATION_MODEL_BASE_URL")
    
    llm = ChatOpenAI(
        model=cfg['config'].get("model"),
        api_key=api_key,
        base_url=base_url,
        temperature=cfg['config'].get('temperature', 0.7),
        streaming=True,
        timeout=cfg['config'].get('timeout', 600),
        extra_body={
            "thinking": {
                "type": cfg['config'].get('thinking', 'disabled')
            }
        },
        default_headers=default_headers(ctx) if ctx else {}
    )
    
    return create_agent(
        model=llm,
        system_prompt=cfg.get("sp"),
        tools=[monitor_fangchan_data, generate_fangchan_excel, send_fangchan_email_report],
        checkpointer=get_memory_saver(),
        state_schema=AgentState,
    )
