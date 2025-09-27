
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

def main():
    
    load_dotenv()

    api_key = os.getenv("SILICONFLOW_API_KEY")
    base_url = os.getenv("SILICONFLOW_API_BASE")
    model_name = os.getenv("MODEL_NAME")

    llm = ChatOpenAI(
        model=model_name,
        api_key=api_key,
        base_url=base_url,
    )

    resp = llm.invoke("should i leave the girl who i don't love anymore")
    print(resp.content)

if __name__ == "__main__":
    main()

# API 配置
SILICONFLOW_API_KEY="sk-***"
SILICONFLOW_API_BASE="https://api.siliconflow.cn/v1"

# 模型选择（改这里就能切换）
MODEL_NAME=Qwen/Qwen2.5-72B-Instruct
# MODEL_NAME=Pro/deepseek-ai/DeepSeek-R1

