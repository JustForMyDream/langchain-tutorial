# -*- coding: utf-8 -*-
import dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, ToolMessage
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate
import os

dotenv.load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")

llm = ChatOpenAI(model="qwen-max", temperature=0.7)


@tool
def calculator(expression: str) -> str:
    """执行数学计算表达式

    Args:
        expression: 数学表达式，如 "2 + 2", "10 * 5", "100 / 4"

    Returns:
        计算结果
    """
    allowed_chars = set('0123456789+-*/.() ')
    if not all(c in allowed_chars for c in expression):
        return "错误：表达式包含非法字符"
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"计算错误: {str(e)}"


@tool
def get_current_weather(city: str) -> str:
    """获取指定城市的当前天气

    Args:
        city: 城市名称，如 "北京"、"上海"、"东京"

    Returns:
        天气信息
    """
    weather_db = {
        "北京": "晴 25°C",
        "上海": "多云 28°C",
        "东京": "雨 22°C",
        "纽约": "晴 20°C",
        "伦敦": "阴 15°C",
        "巴黎": "晴 18°C"
    }
    return weather_db.get(city, f"未知城市 {city}")


tools = [calculator, get_current_weather]

llm_with_tools = llm.bind_tools(tools)


def react_traditional_single_tool(user_question: str):
    print(f"\n{'='*60}")
    print(f"ReAct 模式单工具调用 - 问题：{user_question}")
    print(f"{'='*60}\n")

    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="""你是一个助手，使用 ReAct (Reasoning + Acting) 模式来解决问题。

ReAct模式的思维链：
1. Thought (思考): 分析问题，决定是否需要调用工具
2. Action (行动): 调用工具，参数使用JSON格式
3. Observation (观察): 获取工具返回的结果
4. 如果问题已解决，给出最终答案；否则重复1-3步骤

你有两个可用工具：
- calculator: 执行数学计算，输入是表达式字符串
- get_current_weather: 获取城市天气，输入是城市名

请通过工具调用来回答问题。"""),
        HumanMessage(content=user_question),
    ])

    messages = list(prompt.messages)

    print("--- ReAct 推理过程 ---\n")

    for turn in range(5):
        print(f"[第 {turn + 1} 轮]")

        response = llm_with_tools.invoke(messages)

        if hasattr(response, 'tool_calls') and response.tool_calls:
            for tool_call in response.tool_calls:
                print(f"Thought: 需要调用工具 {tool_call['name']}")
                print(f"Action: {tool_call['name']}({tool_call['args']})")
                tool_result = next(t.invoke(tool_call['args']) for t in tools if t.name == tool_call['name'])
                print(f"Observation: {tool_result}")
                messages.append(response)
                messages.append(ToolMessage(tool_call_id=tool_call['id'], content=str(tool_result)))
                print()
        elif hasattr(response, 'content') and response.content:
            print(f"最终回复: {response.content}")
            messages.append(response)
            break

    print(f"\n{'='*60}")
    print("推理完成")
    print(f"{'='*60}")


if __name__ == "__main__":
    print("=== ReAct 模式 - 单工具调用示例 (传统方式) ===\n")

    print("本demo展示如何使用传统的ReAct模式进行单工具调用\n")

    demo_questions = [
        "请帮我计算 125 + 347 的结果",
        "北京现在的天气怎么样？",
    ]

    for question in demo_questions:
        react_traditional_single_tool(question)

    print(f"\n{'='*60}")
    print("ReAct 模式说明")
    print(f"{'='*60}")
    print("""
ReAct (Reasoning + Acting) 核心思想：
1. Thought: 思考当前问题，决定是否需要工具
2. Action: 通过 bind_tools() 强制模型调用工具
3. Observation: 获取工具返回结果，继续推理或给出答案

传统ReAct特点：
- 使用 prompt engineering 实现思考链
- 显式展示 Thought → Action → Observation 过程
- 通过 bind_tools() 让模型真正执行工具调用
- 适合简单任务和教学演示
""")
