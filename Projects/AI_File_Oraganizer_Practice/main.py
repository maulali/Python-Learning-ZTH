from agent import agent_new
from langchain.messages import HumanMessage



print("FOLDER SEARCH AGENT ")
print("="*100)

while True:
    
    user_input = input("Enter the path : ")
    
    if user_input.lower().strip() in ['exit','by']:
        print("ByBy")
        break 

    result = agent_new.invoke({
        "messages": [HumanMessage(content=user_input)]
    })
    print(result['messages'][-1].content)
    
    
    