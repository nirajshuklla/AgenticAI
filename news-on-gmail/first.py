from langgraph.graph import StateGraph, START, END
from typing import TypedDict


# define state
class BMIState(TypedDict):
    weight: float
    height: float
    bmi: float

def calculatebmi(state: BMIState) -> BMIState:
    weight = state['weight']
    height = state['height']
    bmi = weight / (height ** 2)
    state['bmi'] = round(bmi, 2)
    return state

# define graph
graph = StateGraph(BMIState)

# add nodes to graph
graph.add_node('Calculate_BMI', calculatebmi)

# add edges to graph
graph.add_edge(START, 'Calculate_BMI')
graph.add_edge('Calculate_BMI', END)

# compile graph
workflow = graph.compile()

# execute graph
initial_state = {'weight': 80, 'height': 1.75}
output_state = workflow.invoke(initial_state)
print(output_state)