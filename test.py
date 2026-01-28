from langchain_core.tools.structured import StructuredTool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_community.tools import MoveFileTool
from langchain_core.utils.function_calling import convert_to_openai_function
import os
import dotenv

# 前提：加载配置文件
dotenv.load_dotenv()

# 2. 初始化模型
model = ChatOpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url=os.getenv("DASHSCOPE_BASE_URL"),
    model_name="qwen-plus",
)

tools = [MoveFileTool()]

functions = [convert_to_openai_function(t) for t in tools]

# messages = [HumanMessage(content="将文件a移动到桌面")]
messages = [HumanMessage(content="查询一下北京的天气")]

response = model.invoke(
    input=messages,
    functions=functions
)

print(response)
