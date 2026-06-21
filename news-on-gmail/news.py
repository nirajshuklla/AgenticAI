import sys
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
from typing import TypedDict
from ddgs import DDGS
from AgenticAI.firstflow.gmail_sender import send_email

sys.stdout.reconfigure(encoding='utf-8')

MY_EMAIL = 'nirajshuk@gmail.com'


llm = ChatOllama(model="gpt-oss:20b")


# define state
class ToolsState(TypedDict):
    query: str
    results: list
    summary: str


def fetch_tools(state: ToolsState) -> ToolsState:
    query = state['query']
    with DDGS() as ddgs:
        results = list(ddgs.text(query, region='wt-wt', max_results=5))
    state['results'] = results
    return state


def summarize_tools(state: ToolsState) -> ToolsState:
    results = state['results']
    results_text = "\n\n".join(
        f"Title: {r['title']}\nBody: {r.get('body', '')}\nURL: {r.get('href', '')}"
        for r in results
    )
    prompt = (
        "Here are raw web search results about AI tools. From them, identify the top 5 AI tools. "
        "Format the response as clean HTML suitable for an email body: use an <h2> title, "
        "and for each tool an <h3> with the tool name followed by a <p> with a 2-3 sentence "
        "explanation of what it does and how it works, plus a <a> link to its source URL. "
        "Do not wrap the output in markdown code fences, return raw HTML only.\n\n"
        f"{results_text}"
    )
    response = llm.invoke(prompt)
    state['summary'] = response.content
    return state


def email_tools(state: ToolsState) -> ToolsState:
    send_email(MY_EMAIL, f"Top AI tools update: {state['query']}", state['summary'], is_html=True)
    return state


# define graph
graph = StateGraph(ToolsState)

# add nodes to graph
graph.add_node('Fetch_Tools', fetch_tools)
graph.add_node('Summarize_Tools', summarize_tools)
graph.add_node('Email_Tools', email_tools)

# add edges to graph
graph.add_edge(START, 'Fetch_Tools')
graph.add_edge('Fetch_Tools', 'Summarize_Tools')
graph.add_edge('Summarize_Tools', 'Email_Tools')
graph.add_edge('Email_Tools', END)

# compile graph
workflow = graph.compile()


# execute graph
initial_state = {'query': 'top 5 AI tools in 2026 and how they work'}
output_state = workflow.invoke(initial_state)
print(output_state['summary'])
print(f"\nSent to {MY_EMAIL}")
