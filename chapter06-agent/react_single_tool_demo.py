# -*- coding: utf-8 -*-
import dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, ToolMessage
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
        "西安": {"lat": 34.2619, "lon": 108.9463},
        "重庆": {"lat": 29.4316, "lon": 106.9123},
        "天津": {"lat": 39.0842, "lon": 117.2009},
        "苏州": {"lat": 31.3251, "lon": 120.6295},
        "郑州": {"lat": 34.7466, "lon": 113.6253},
        "长沙": {"lat": 28.2280, "lon": 112.9388},
        "青岛": {"lat": 36.0671, "lon": 120.3826},
        "济南": {"lat": 36.6782, "lon": 116.9850},
        "哈尔滨": {"lat": 45.8038, "lon": 126.5349},
        "沈阳": {"lat": 41.8045, "lon": 123.4328},
        "大连": {"lat": 38.9140, "lon": 121.6147},
        "厦门": {"lat": 24.4798, "lon": 118.0894},
        "福州": {"lat": 26.0753, "lon": 119.2832},
        "合肥": {"lat": 31.8654, "lon": 117.2272},
        "石家庄": {"lat": 38.0423, "lon": 114.5025},
        "太原": {"lat": 37.8716, "lon": 112.5492},
        "昆明": {"lat": 25.0389, "lon": 102.7183},
        "南宁": {"lat": 22.8170, "lon": 108.3200},
        "南昌": {"lat": 28.6878, "lon": 115.8921},
        "长春": {"lat": 43.8868, "lon": 125.3245},
        "贵阳": {"lat": 26.5726, "lon": 106.7132},
        "兰州": {"lat": 36.0611, "lon": 103.8343},
        "呼和浩特": {"lat": 40.8173, "lon": 111.6708},
        "乌鲁木齐": {"lat": 43.8268, "lon": 87.6169},
        "海口": {"lat": 20.0443, "lon": 110.3468},
        "珠海": {"lat": 22.2754, "lon": 113.5679},
        "东莞": {"lat": 23.0278, "lon": 113.7525},
        "佛山": {"lat": 23.0208, "lon": 113.1045},
        "东京": {"lat": 35.6762, "lon": 139.6503},
        "纽约": {"lat": 40.7128, "lon": -74.0060},
        "伦敦": {"lat": 51.5074, "lon": -0.1278},
        "巴黎": {"lat": 48.8566, "lon": 2.3522},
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
                    0: "晴",
                    1: "晴",
                    2: "多云",
                    3: "阴",
                    45: "雾",
                    48: "雾",
                    51: "小雨",
                    53: "小雨",
                    55: "小雨",
                    56: "冻雨",
                    57: "冻雨",
                    61: "中雨",
                    63: "中雨",
                    65: "大雨",
                    66: "冻雨",
                    67: "冻雨",
                    71: "小雪",
                    73: "小雪",
                    75: "大雪",
                    77: "雪粒",
                    80: "阵雨",
                    81: "阵雨",
                    82: "阵雨",
                    85: "阵雪",
                    86: "阵雪",
                    95: "雷暴",
                    96: "雷暴",
                    99: "雷暴",
                }
                
                weather_desc = weather_codes.get(weather_code, "未知")
                
                result = f"{city}天气：{weather_desc}，温度 {temp}°C，湿度 {humidity}%，风速 {wind_speed} km/h"
                return result
            else:
                return f"获取 {city} 天气数据失败"
        else:
            return f"查询天气失败，HTTP状态码: {response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"网络请求失败: {str(e)}"
    except Exception as e:
        return f"处理天气数据时出错: {str(e)}"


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
- get_current_weather: 获取城市天气（真实数据），输入是城市名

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

    print("本demo展示如何使用传统的ReAct模式进行单工具调用")
    print("天气数据来源于 Open-Meteo API（真实数据）\n")

    demo_questions = [
        "请帮我计算 125 + 347 的结果",
        "北京现在的天气怎么样？",
        "上海现在的天气怎么样？",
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

支持的城市：
北京、上海、广州、深圳、杭州、南京、成都、武汉、西安、重庆等30+国内城市
东京、纽约、伦敦、巴黎等国际城市
""")
