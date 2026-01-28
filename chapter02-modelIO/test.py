from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.memory import ChatMessageHistory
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

history = ChatMessageHistory()

history.add_user_message("你好")

history.add_ai_message("很高兴认识你")

print(history.messages)
