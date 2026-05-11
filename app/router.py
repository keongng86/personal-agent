from typing import TypedDict

class State(TypedDict, total=False):
    input: str
    intent: str
    output: str

def router_node(state: State) -> State:
    # If image bytes exist, route to OCR
    if "image_bytes" in state and state["image_bytes"] is not None:
        return {"intent": "ocr"}

    # If no text input exists, default to chat
    if "input" not in state or state["input"] is None:
        return {"intent": "chat"}

    text = state["input"].lower()

    if "email" in text:
        return {"intent": "email"}
    if "calendar" in text or "schedule" in text:
        return {"intent": "calendar"}
    if "remember" in text:
        return {"intent": "memory"}

    return {"intent": "chat"}