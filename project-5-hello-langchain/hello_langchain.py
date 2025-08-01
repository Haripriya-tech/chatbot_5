from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

# Step 1: load environment variables from .env
load_dotenv()


# Step 2: Get API key and model
google_api_key = os.getenv("GEMINI_API_KEY")
model = "gemini-2.5-flash-lite"

#the below """  """ is like a comment line (ai can read it)
def run_hello_langchain():
    """
    Instantiates a ChatGoogleGenerativeAI model,
    Invoke it with a simple prompt,
    prints the model's response
    """
    
    
    llm = ChatGoogleGenerativeAI(model=model,
                                 google_api_key=google_api_key)
    response = llm.invoke("Explain RLHF !")
    print(response.content)


run_hello_langchain()


