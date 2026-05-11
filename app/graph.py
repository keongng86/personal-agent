from typing import TypedDict
from langgraph.graph import StateGraph, END
from app.router import router_node
from app.ocr import ocr_node

class State(TypedDict, total=False):
    input: str
    intent: str
    image_bytes: bytes
    ocr_text: str
    output: str

def chat_node(state: State) -> State:
    # If OCR text exists, return it directly
    if "ocr_text" in state and state["ocr_text"] is not None:
        return {"output": state["ocr_text"]}

    # If text input exists, echo it
    if "input" in state and state["input"] is not None:
        return {"output": f"You said: {state['input']}"}

    # Fallback
    return {"output": "No input received."}

graph = StateGraph(State)

graph.add_node("router", router_node)
graph.add_node("ocr", ocr_node)
graph.add_node("chat", chat_node)

graph.set_entry_point("router")

# Routing logic for now:
graph.add_edge("router", "chat")   # default
graph.add_edge("router", "ocr")    # when router decides it's an image
graph.add_edge("ocr", "chat")      # temporary: send OCR text to chat
graph.add_edge("chat", END)

app_graph = graph.compile()