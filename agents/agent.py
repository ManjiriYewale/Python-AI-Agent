from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver

from config import OPENROUTER_API_KEY, BASE_URL, MODEL_NAME
from tools.tool_list import TOOLS
from prompts.system_prompt import SYSTEM_PROMPT

llm = ChatOpenAI(
    model=MODEL_NAME,
    api_key=OPENROUTER_API_KEY,
    base_url=BASE_URL,
    temperature=0.7,
    max_tokens=512,
)

memory = InMemorySaver()

agent = create_react_agent(
    model=llm,
    tools=TOOLS,
    prompt=SYSTEM_PROMPT,
    checkpointer=memory,
)