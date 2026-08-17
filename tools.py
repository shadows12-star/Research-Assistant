from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient

import os
from dotenv import load_dotenv

load_dotenv()
from rich import print
tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
@tool
def web_search(query:str)->str:
    """"
    Search The Web For Recent And Reliable Information On A Given Topic Using Tavily API.
    Returns Titles,Urls,And Snippets
    """
    results=tavily.search(query=query,
                    max_results=5)
    out=[]
    for result in results["results"]:
        out.append(
            f'Title: {result["title"]}\nURL: {result["url"]}\nSnippet: {result["content"]}\n'
        )
    return "\n".join(out)



@tool
def scrape_url(url: str) -> str:
    """
    Scrape and return clear text content from a given URL for deeper analysis. This tool is useful for extracting information from web pages to provide context for further processing or analysis.
    """
    try:
     resp=requests.get(url,timeout=10,headers={"User-Agent":"Mozilla/5.0"}
                      )
     soup=BeautifulSoup(resp.text,"html.parser")
     for tag in soup(["script","style","nav","footer","header"]):
        tag.decompose()
     return soup.get_text(separator="\n",strip=True)[:3000]         
    except requests.RequestException as e:
        return f"Error fetching website: {e}"
    except Exception as e:
        return f"Error scraping website: {e}"

