import os
import certifi
import requests
from dotenv import load_dotenv

from langchain.tools import tools 
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient

#------------------------------------------------------
load_dotenv()
os.environ['SSL_CERT_FILE'] = certifi.where()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
TAVILY_API_KEY = os.getenv('TAVILY_API_KEY')
#-------------------------------------------------------

tavily = TavilyClient(api_key=TAVILY_API_KEY)

@tools
def search_tool(query: str) -> str:
   """Search the web for recent and up-to-date information about a given query using Tavily."""
   results = tavily.search(query=query,max_results=5)
   out = []
   for res in results['results']:
    out.append(f"Title: {res.get('title', 'N/A')} | URL: {res.get('url', 'N/A')} | Snippet: {res.get('content', 'N/A')[:300]}\n")
   return "\n--\n".join(out)