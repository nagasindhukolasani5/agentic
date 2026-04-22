from langchain_core.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

print(os.getenv('GOOGLE_CLOUD_PROJECT'))
load_dotenv()
print(os.getenv('GOOGLE_CLOUD_PROJECT'))
project = os.getenv('GOOGLE_CLOUD_PROJECT')

os
# Model
test_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite", vertexai=True,
    project=project
)

response=test_llm.invoke("what is capital of paris?")
print(response.content)
# prompt
