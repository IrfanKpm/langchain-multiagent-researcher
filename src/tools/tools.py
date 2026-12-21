import os
import certifi
import requests
from dotenv import load_dotenv

from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient

from bs4 import BeautifulSoup
from readability import Document
import trafilatura
import re

#------------------------------------------------------
load_dotenv()
os.environ['SSL_CERT_FILE'] = certifi.where()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
TAVILY_API_KEY = os.getenv('TAVILY_API_KEY')
#-------------------------------------------------------

tavily = TavilyClient(api_key=TAVILY_API_KEY)

@tool
def search_tool(query: str) -> str:
   """Search the web for recent and up-to-date information about a given query using Tavily."""
   results = tavily.search(query=query,max_results=5)
   out = []
   for res in results['results']:
    out.append(f"Title: {res.get('title', 'N/A')} | URL: {res.get('url', 'N/A')} | Snippet: {res.get('content', 'N/A')[:300]}\n")
   return "\n--\n".join(out)


@tool
def scrape_tool(url: str) -> str:
    """
    Extract readable content from a webpage.
    Uses direct scraping first and Tavily Extract as fallback.
    """

    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": (
                "text/html,application/xhtml+xml,"
                "application/xml;q=0.9,*/*;q=0.8"
            ),
            "Accept-Language": "en-US,en;q=0.9",
        }
        try:
            response = requests.get(
                url,
                timeout=15,
                headers=headers
            )
            response.raise_for_status()
            html = response.text
            # 1. Trafilatura
            content = trafilatura.extract(
                html,
                include_links=False,
                include_images=False
            )
            # 2. Readability fallback
            if not content:
                doc = Document(html)
                soup = BeautifulSoup(doc.summary(), "html.parser")
                content = soup.get_text(separator=" ", strip=True)
            # 3. BeautifulSoup fallback
            if not content:
                soup = BeautifulSoup(html, "html.parser")
                for tag in soup([
                    "script", "style", "nav",
                    "footer", "header", "aside"
                ]):
                    tag.decompose()
                content = soup.get_text(separator=" ", strip=True)
            content = re.sub(r"\s+", " ", content or "").strip()
            if content:
                return content[:10000]
            raise ValueError("No readable content found")
        except (requests.RequestException, ValueError):
            # Fallback to Tavily Extract
            extracted = tavily.extract(
                urls=[url],
                extract_depth="advanced",
                format="text"
            )
            results = extracted.get("results", [])
            if results and results[0].get("raw_content"):
                return results[0]["raw_content"][:10000]
            return f"Tavily could not extract content from: {url}"
    except Exception as e:
        return f"Error scraping webpage: {str(e)}"



