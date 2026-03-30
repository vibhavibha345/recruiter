from langchain.llms import OpenAI

llm = OpenAI(api_key="YOUR_API_KEY")

def chatbot_response(prompt):
    return llm(prompt)