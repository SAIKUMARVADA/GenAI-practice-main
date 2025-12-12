import os
from langchain.chat_models import init_chat_model
from langfuse import get_client
 
# Get keys for your project from the project settings page: https://cloud.langfuse.com
os.environ["LANGFUSE_PUBLIC_KEY"] = "pk-lf-6ccf385f-899f-4bc3-bdd4-fa3a8a1d0e04" 
os.environ["LANGFUSE_SECRET_KEY"] = "sk-lf-7eec4f06-06c5-4dc6-bfeb-6ef9a516e49f" 
os.environ["LANGFUSE_HOST"] = "https://cloud.langfuse.com" # 🇪🇺 EU region
# os.environ["LANGFUSE_HOST"] = "https://us.cloud.langfuse.com" # 🇺🇸 US region

os.environ["GOOGLE_API_KEY"] = "AIzaSyBz0JFDvgWTbP5VLnmKbzBZ4qasyuMo8xg"


 
langfuse = get_client()
 
# Verify connection
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")

llm = init_chat_model("google_genai:gemini-2.0-flash")