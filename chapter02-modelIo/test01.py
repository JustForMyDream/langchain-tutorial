from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
import dotenv
import os

dotenv.load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
messages = [
    SystemMessage(content="你是一个专业的法律问答机器人"),
    HumanMessage(content="法律问答机器人的作用是什么？")
]
llm = ChatOpenAI(model="qwen-max",streaming=True)
system_prompt = SystemMessage(content="你是一个专业的法律问答机器人")
human_prompt = HumanMessage(content="法律问题：")
# response = llm.invoke(messages)
for chunk in llm.stream(messages):
    print(chunk.content, end="",flush=True)

# print(response.content)
