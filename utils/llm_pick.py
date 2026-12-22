from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()

def pick_llm(level: str):
    if level.lower() == "low":
        llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0)
    elif level == "medium":
        llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0)
    elif level == "high":
            llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0)
    else:
        raise ValueError(f"Unsupported level: {level}")

    return llm

if __name__ == "__main__":
    llm_obj = pick_llm("low")

    print(llm_obj.invoke("Hello, how are you?"))