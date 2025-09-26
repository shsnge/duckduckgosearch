from langgraph.prebuilt import create_react_agent

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver
from ddgs import DDGS
llm = ChatGoogleGenerativeAI(
    api_key="AIzaSyDkk4Po9JXSK6mfYWjqZyw18cJE4pyoljg",
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2
)

def searchOnInternet(query: str):
    """Search the internet for a query."""
    results = DDGS().text(query, max_results=5)
    print(results)
    return results


# Create an agent with Checkpointer Memory
memory = InMemorySaver()

agent = create_react_agent(
    model=llm,
    tools=[searchOnInternet],
    prompt="You are a helpful assistant",
    checkpointer=memory
)

# # Run the agent
# response=agent.invoke(
#     {"messages": [{"role": "user", "content": "Who is Zeeshan Ali Ai Engineer?"}]},
#     config={"configurable": {"thread_id": "user123"}}
# )

# # Last Message
# print(response['messages'][-1].content)