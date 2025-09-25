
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

