from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, HumanMessage,SystemMessage 
import os


# Load .env file
load_dotenv()

# Create model
model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.9
)
print("chosse your AI MODEL")
print("press 1 for angry mode")
print("press 2 for funny mode")
print("press 3 for sad mode")
choice = int(input("Enter your choice: "))
if choice ==1:
    mode = "You are an angery AI agent . You respond agressively and impatiently"
elif choice ==2:
    mode = "You are a funny ai assistant."
elif choice ==3:
    mode = "You are a sad ai assistant."
message=[
    SystemMessage(content=mode)
]
print("\n------------------ Welcome (type 0 to exit) ------------------")
while True:
   

    prompt = input("You: ")
    message.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response = model.invoke(message)
    message.append(AIMessage(content=response.content))
    print("Bot:", response.content)

print(message)