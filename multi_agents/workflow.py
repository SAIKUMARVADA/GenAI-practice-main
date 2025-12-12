# Build workflow
workflow = StateGraph(State)

workflow.add_node("extract_text", extract_text)
workflow.add_node("extract_entities", extract_entities)
workflow.add_node("summarize_layman", summarize_layman)
workflow.add_node("recommend_lifestyle", recommend_lifestyle)

# Define edges
workflow.add_edge(START, "extract_text")
workflow.add_edge("extract_text", "extract_entities")
workflow.add_edge("extract_entities", "summarize_layman")
workflow.add_edge("summarize_layman", "recommend_lifestyle")
workflow.add_edge("recommend_lifestyle", END)

# Compile chain
chain = workflow.compile()

# Show workflow
#display(Image(chain.get_graph().draw_mermaid_png()))

# Simulate run
state = chain.invoke({"input_file_path": './reports_simplification/lft.webp'},
                    config={"callbacks": [langfuse_handler]})
print("Extracted Content:\n", state["file_content"])
print("\nEntities:\n", state["medical_entities"])
print("\nSummary:\n", state["layman_summary"])
print("\nRecommendations:\n", state["recommendations"])

# Initialize Langfuse CallbackHandler for Langchain (tracing)

 #masndjebifewrnfig

