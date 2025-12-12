from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage

from langfuse.langchain import CallbackHandler

langfuse_handler = CallbackHandler()

llm = init_chat_model("google_genai:gemini-2.0-flash")

# Define state
class State(TypedDict):
    input_file_path: str
    file_content: str
    medical_entities: str
    layman_summary: str
    recommendations: str
        

# 🧾 Step 1: Extract raw medical content (text block or structured)
def extract_text(state: State):
    prompt = (
        "You are a skilled medical AI assistant. Extract structured data from this diagnostic report.\n\n"
        "Return ONLY a **valid JSON object** with key medical parameters like vitals, lab values, and diagnoses.\n"
        "Do not include any explanations, markdown, or extra text.\n\n"
        f"Report content:\n{state['input_file_path']}"  # Replace with actual text if preprocessed
    )
    result = llm.invoke(prompt)
    return {"file_content": result.content.strip()}


# 🧠 Step 2: Extract medical entities or summarize the extracted data
def extract_entities(state: State):
    prompt = (
        "Extract important medical entities from this structured report content. "
        "Focus on vitals, lab values, conditions, and abnormalities.\n\n"
        f"{state['file_content']}"
    )
    result = llm.invoke(prompt)
    return {"medical_entities": result.content.strip()}


# 💬 Step 3: Translate medical data to layman summary
def summarize_layman(state: State):
    prompt = (
        "Explain the following medical findings in simple terms for a non-medical person:\n\n"
        f"{state['medical_entities']}"
    )
    result = llm.invoke(prompt)
    return {"layman_summary": result.content.strip()}


# 🏃‍♀️ Step 4: Suggest lifestyle recommendations
def recommend_lifestyle(state: State):
    prompt = (
        "Based on these simplified findings, suggest appropriate and practical lifestyle changes:\n\n"
        f"{state['layman_summary']}"
    )
    result = llm.invoke(prompt)
    return {"recommendations": result.content.strip()}


