from src.llm import llm

response = llm.invoke("Reply only with: Groq Working")

print(response.content)