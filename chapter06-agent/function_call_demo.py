# -*- coding: utf-8 -*-
import dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate
import os
import requests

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
    """获取指定城市的当前天气（真实数据）

    Args:
        city: 城市名称，如 "北京"、"上海"、"东京"、"纽约"

    Returns:
        天气信息，包含温度、天气状况、湿度、风速等
    """
    city_lat_lon = {
        "北京": {"lat": 39.9042, "lon": 116.4074},
        "上海": {"lat": 31.2304, "lon": 121.4737},
        "广州": {"lat": 23.1291, "lon": 113.2644},
        "深圳": {"lat": 22.5431, "lon": 114.0579},
        "杭州": {"lat": 30.2741, "lon": 120.1552},
        "南京": {"lat": 32.0603, "lon": 118.7969},
        "成都": {"lat": 30.5728, "lon": 104.0668},
        "武汉": {"lat": 30.5928, "lon": 114.3055},
        "东京": {"lat": 35.6762, "lon": 139.6503},
        "纽约": {"lat": 40.7128, "lon": -74.0060},
    }

    if city not in city_lat_lon:
        return f"暂不支持查询 {city} 的天气，支持的城市：{', '.join(city_lat_lon.keys())}"

    try:
        coords = city_lat_lon[city]
        url = f"https://api.open-meteo.com/v1/forecast?latitude={coords['lat']}&longitude={coords['lon']}&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&timezone=Asia/Shanghai"
        
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            current = data.get('current', {})
            
            if current:
                temp = current.get('temperature_2m', '')
                humidity = current.get('relative_humidity_2m', '')
                weather_code = current.get('weather_code', '')
                wind_speed = current.get('wind_speed_10m', '')
                
                weather_codes = {
                    0: "晴", 1: "晴", 2: "多云", 3: "阴",
                    45: "雾", 48: "雾",
                    51: "小雨", 53: "小雨", 55: "小雨",
                    61: "中雨", 63: "中雨", 65: "大雨",
                    71: "小雪", 73: "小雪", 75: "大雪",
                    80: "阵雨", 81: "阵雨", 82: "阵雨",
                    95: "雷暴", 96: "雷暴", 99: "雷暴",
                }
                
                weather_desc = weather_codes.get(weather_code, "未知")
                return f"{city}天气：{weather_desc}，温度 {temp}°C，湿度 {humidity}%，风速 {wind_speed} km/h"
            else:
                return f"获取 {city} 天气数据失败"
        else:
            return f"查询天气失败，HTTP状态码: {response.status_code}"
    except Exception as e:
        return f"获取天气失败: {str(e)}"


tools = [calculator, get_current_weather]

llm_with_tools = llm.bind_tools(tools)


def function_call_demo(user_question: str):
    print(f"\n{'='*60}")
    print(f"Function Call 模式 - 用户问题：{user_question}")
    print(f"{'='*60}\n")

    messages = [
        SystemMessage(content="你是一个智能助手，可以调用工具来回答问题。"),
        HumanMessage(content=user_question)
    ]

    print("--- Function Call 执行过程 ---\n")

    response = llm_with_tools.invoke(messages)
    print(f"LLM 响应类型: {type(response).__name__}")
    
    if hasattr(response, 'tool_calls') and response.tool_calls:
        print(f"\n检测到工具调用请求:")
        for tool_call in response.tool_calls:
            print(f"  工具名称: {tool_call['name']}")
            print(f"  调用参数: {tool_call['args']}")
            
            tool_result = None
            for tool in tools:
                if tool.name == tool_call['name']:
                    tool_result = tool.invoke(tool_call['args'])
                    break
            
            print(f"  工具返回: {tool_result}")
            
            messages.append(response)
            messages.append(ToolMessage(tool_call_id=tool_call['id'], content=str(tool_result)))
        
        print("\n--- 生成最终回复 ---\n")
        final_response = llm.invoke(messages)
        print(f"最终回复: {final_response.content}")
    else:
        print(f"直接回复: {response.content}")

    print(f"\n{'='*60}")
    print("Function Call 完成")
    print(f"{'='*60}")


if __name__ == "__main__":
    print("=== Function Call 模式 - 工具调用示例 ===\n")

    print("本demo展示如何使用 Function Call 模式进行工具调用")
    print("特点：直接利用大模型的函数调用能力，无需显式的思考链\n")

    demo_questions = [
        "请计算 25 * 4 + 30 的结果",
        "深圳今天天气怎么样？",
        "东京现在多少度？",
    ]

    for question in demo_questions:
        function_call_demo(question)

    print(f"\n{'='*60}")
    print("Function Call 模式说明")
    print(f"{'='*60}")
    print("""
Function Call 模式核心思想：
1. 大模型根据用户问题自动判断是否需要调用工具
2. 通过 bind_tools() 将工具绑定到LLM
3. LLM 返回工具调用请求（tool_calls）
4. 执行工具调用并获取结果
5. 将结果返回给LLM生成最终回复

Function Call 特点：
- 利用大模型原生的函数调用能力
- 无需手动设计思考链prompt
- 代码简洁，易于实现
- 适合简单的单工具调用场景

与 ReAct 模式对比：
- ReAct：显式的 Thought → Action → Observation 循环
- Function Call：隐式的工具调用决策，更简洁

支持的工具：
- calculator: 数学计算
- get_current_weather: 实时天气查询
""")
