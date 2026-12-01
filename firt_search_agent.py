from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from tavily import TavilyClient

tavily = TavilyClient()

@tool
def serach_text(query:str)->str:
    """
    Tool that search overthe internet
    Arguments:
        query (str): The query to search for.
    Returns:
        str: The result of the search.
    """
    return tavily.search(query=query)
    #return "tokiyo wather is sunny and temperature is 25 degrees celsius"


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
tools = [serach_text]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":HumanMessage(content="search 3 job posting for langchain engineer in india")})
    print(result)
   

if __name__ == "__main__":
    main()