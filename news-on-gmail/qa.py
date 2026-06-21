from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from dotenv import load_dotenv


load_dotenv()

class QAState(TypedDict):
    question: str
    answer: str



# define graph
graph = StateGraph(QAState)

# add nodes to graph


# add edges to graph



# compile graph




# execute graph