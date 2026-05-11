from typing import TypedDict
from langgraph.graph import StateGraph, END

# Define the state structure
class State(TypedDict, total=False):
    input: str
    output: str

# Define a simple node
def echo_node(state: State) -> State:
    return {"output": f"You said: {state['input']}"}

# Build the graph
graph = StateGraph(State)

graph.add_node("echo", echo_node)

# Entry point
graph.set_entry_point("echo")

# End the graph after echo
graph.add_edge("echo", END)

# Compile
app_graph = graph.compile()